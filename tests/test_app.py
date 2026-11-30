"""Tests for the menu application, the report layer and the web dashboard."""
import http.client
import json
import threading
import unittest

import app_web
import main
import reporting


def run_menu(inputs):
    """Run the menu with scripted input; returns the printed text."""
    feed = iter(inputs)
    printed = []
    main.main_loop(lambda prompt="": next(feed), printed.append)
    return "\n".join(printed)


class TestMenu(unittest.TestCase):
    def test_exit(self):
        self.assertIn("Goodbye", run_menu(["6"]))

    def test_invalid_menu_choices_do_not_crash(self):
        text = run_menu(["abc", "", "9", "0", "6"])
        self.assertEqual(text.count("is not a valid option"), 4)

    def test_hanoi_with_invalid_then_valid_input(self):
        text = run_menu(["1", "x", "-2", "3", "n", "n", "", "6"])
        self.assertIn("Invalid input", text)
        self.assertIn("Total moves made           : 7", text)

    def test_hanoi_back(self):
        self.assertIn("Goodbye", run_menu(["1", "b", "6"]))

    def test_tree_and_huffman_and_graphs(self):
        text = run_menu(["2", "n", "", "3", "zzz", "abcde", "n", "", "4", "n", "",
                         "5", "n", "", "6"])
        self.assertIn("Pre-order traversal", text)
        self.assertIn("Symbols not in the Huffman table", text)
        self.assertIn("A -> D -> H -> E -> J -> L", text)
        self.assertIn("Total MST weight: 42", text)

    def test_input_ending_is_handled(self):
        printed = []
        main.main_loop(lambda prompt="": (_ for _ in ()).throw(EOFError()), printed.append)
        self.assertTrue(any("Goodbye" in p for p in printed))


class TestReports(unittest.TestCase):
    def test_hanoi_counts(self):
        self.assertIn("2^5 - 1 = 31", reporting.hanoi_report(5))
        with self.assertRaises(ValueError):
            reporting.hanoi_report("abc")

    def test_huffman_numbers(self):
        text = reporting.huffman_report("abcde")
        self.assertIn("= 96 bits", text)
        self.assertIn("138 bits", text)
        self.assertIn("Encoded length: 14 bits", text)

    def test_figure_1_answer(self):
        text = reporting.graph_report(1)
        self.assertIn("Cost : 4 + 9 + 4 + 2 + 1 = 20", text)
        self.assertIn("Total MST weight: 35", text)

    def test_large_hanoi_report_is_shortened(self):
        text = reporting.hanoi_report(12)
        self.assertIn("moves not shown", text)
        self.assertIn("= 4095", text)


class TestWebDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = app_web.make_server(0)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        conn.request("GET", path)
        resp = conn.getresponse()
        body = resp.read()
        conn.close()
        return resp.status, resp.getheader("Content-Type"), body

    def test_pages_and_logo(self):
        status, ctype, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn(b"assets/logo.png", body)
        status, ctype, body = self.get("/assets/logo.png")
        self.assertEqual((status, ctype), (200, "image/png"))
        self.assertEqual(self.get("/style.css")[0], 200)
        self.assertEqual(self.get("/app.js")[0], 200)

    def test_api_hanoi(self):
        status, _, body = self.get("/api/hanoi?n=3")
        data = json.loads(body)
        self.assertEqual(status, 200)
        self.assertEqual(len(data["hanoi"]["moves"]), 7)
        self.assertEqual(data["hanoi"]["states"][-1], [[], [], [3, 2, 1]])

    def test_api_invalid_input_returns_400(self):
        for q in ("n=abc", "n=0", "n=99", "n="):
            status, _, body = self.get("/api/hanoi?" + q)
            self.assertEqual(status, 400, q)
            self.assertIn("error", json.loads(body))
        self.assertEqual(self.get("/api/huffman?text=xyz")[0], 400)
        self.assertEqual(self.get("/api/graph?fig=3")[0], 400)

    def test_other_endpoints(self):
        self.assertIn("Pre-order", json.loads(self.get("/api/tree")[2])["text"])
        self.assertIn("= 96 bits", json.loads(self.get("/api/huffman?text=abc")[2])["text"])
        g = json.loads(self.get("/api/graph?fig=1")[2])
        self.assertIn("Cost : 4 + 9 + 4 + 2 + 1 = 20", g["text"])
        status, ctype, _ = self.get(g["images"][0]["url"])
        self.assertEqual((status, ctype), (200, "image/png"))

    def test_path_traversal_blocked(self):
        for bad in ("/diagrams/../app_web.py", "/diagrams/..%2Fapp_web.py",
                    "/diagrams/%2e%2e/main.py", "/assets/../main.py", "/main.py",
                    "/diagrams/notes.txt"):
            self.assertEqual(self.get(bad)[0], 404, bad)


if __name__ == "__main__":
    unittest.main()
