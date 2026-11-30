"""Problem 4 - Reusable weighted graph with Dijkstra's and Prim's algorithms.

* Dijkstra: shortest path from ONE source vertex to every other vertex.
* Prim:     Minimum Spanning Tree (cheapest set of edges that connects ALL
            vertices). It does not care about distance from a source.

They answer different questions, so Dijkstra is never used to build an MST.
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Tuple

INF = math.inf


class GraphError(ValueError):
    """Raised for invalid vertices, edges or weights."""


def fmt(number: float) -> str:
    """Show whole numbers without .0 and infinity as the symbol."""
    if number == INF:
        return "∞"
    return str(int(number)) if float(number).is_integer() else f"{number:g}"


# ------------------------------------------------------------------ results
@dataclass
class DijkstraStep:
    step: int
    vertex: str
    distance: float
    relaxations: List[Tuple[str, float, float, bool]]   # (nbr, old, candidate, updated)
    settled: List[str]
    distances: Dict[str, float]

    def describe(self) -> str:
        lines = [f"Step {self.step}: pick {self.vertex} (distance {fmt(self.distance)}, smallest unsettled)"]
        if not self.relaxations:
            lines.append("    no unsettled neighbours to update")
        for nbr, old, cand, updated in self.relaxations:
            verdict = "UPDATE" if updated else "keep  "
            lines.append(f"    {verdict} {nbr}: {fmt(self.distance)} + w = {fmt(cand)} "
                         f"vs current {fmt(old)}")
        shown = ", ".join(f"{v}={fmt(d)}" for v, d in self.distances.items())
        lines.append(f"    distances: {shown}")
        return "\n".join(lines)


@dataclass
class DijkstraResult:
    source: str
    distances: Dict[str, float]
    previous: Dict[str, Optional[str]]
    steps: List[DijkstraStep] = field(default_factory=list)

    def path_to(self, target: str) -> List[str]:
        """Vertices from the source to *target*; [] if unreachable."""
        if target not in self.distances:
            raise GraphError(f"Unknown vertex {target!r}")
        if self.distances[target] == INF:
            return []
        path, node = [], target
        while node is not None:
            path.append(node)
            node = self.previous[node]
        return path[::-1]

    def cost_to(self, target: str) -> float:
        return self.distances[target]

    def tree_edges(self) -> List[Tuple[str, str]]:
        """Edges of the shortest-path tree (previous[v], v)."""
        return [(p, v) for v, p in self.previous.items() if p is not None]


@dataclass
class PrimStep:
    step: int
    edge: Tuple[str, str, float]
    total: float
    tree_vertices: List[str]

    def describe(self) -> str:
        u, v, w = self.edge
        return (f"Step {self.step}: add edge {u}-{v} (weight {fmt(w)}) | "
                f"running total = {fmt(self.total)} | tree = {{{', '.join(self.tree_vertices)}}}")


@dataclass
class MSTResult:
    start: str
    edges: List[Tuple[str, str, float]]
    total_weight: float
    steps: List[PrimStep]
    spans_all_vertices: bool


# -------------------------------------------------------------------- graph
class Graph:
    """Weighted graph stored as an adjacency list (dict of dicts)."""

    def __init__(self, name: str = "Graph", directed: bool = False) -> None:
        self.name = name
        self.directed = directed
        self._adj: Dict[str, Dict[str, float]] = {}

    # ----------------------------------------------------------- building
    def add_vertex(self, vertex: str) -> None:
        if not isinstance(vertex, str) or not vertex.strip():
            raise GraphError("A vertex must be a non-empty string.")
        self._adj.setdefault(vertex, {})

    def add_edge(self, u: str, v: str, weight: float) -> None:
        for vertex in (u, v):
            if vertex not in self._adj:
                raise GraphError(f"Unknown vertex {vertex!r}: add it first.")
        if u == v:
            raise GraphError("Self-loops are not allowed.")
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise GraphError("Edge weight must be a number.")
        if math.isnan(weight) or weight == INF:
            raise GraphError("Edge weight must be finite.")
        if weight < 0:
            raise GraphError("Negative weights are not supported (Dijkstra needs w >= 0).")
        if v in self._adj[u]:
            raise GraphError(f"Edge {u}-{v} already exists.")
        self._adj[u][v] = weight
        if not self.directed:
            self._adj[v][u] = weight

    @classmethod
    def from_edges(cls, name: str, edges: Iterable[Tuple[str, str, float]],
                   directed: bool = False) -> "Graph":
        graph = cls(name, directed)
        edges = list(edges)
        for u, v, _ in edges:
            graph.add_vertex(u)
            graph.add_vertex(v)
        for u, v, w in edges:
            graph.add_edge(u, v, w)
        return graph

    # ------------------------------------------------------------ queries
    @property
    def vertices(self) -> List[str]:
        return sorted(self._adj)

    def neighbors(self, vertex: str) -> Dict[str, float]:
        self._require(vertex)
        return dict(self._adj[vertex])

    def edges(self) -> List[Tuple[str, str, float]]:
        """Each edge once (u < v for undirected graphs), sorted."""
        seen, result = set(), []
        for u in self.vertices:
            for v, w in sorted(self._adj[u].items()):
                key = (u, v) if self.directed else tuple(sorted((u, v)))
                if key not in seen:
                    seen.add(key)
                    result.append((key[0], key[1], w))
        return sorted(result)

    def has_edge(self, u: str, v: str) -> bool:
        return u in self._adj and v in self._adj[u]

    def _require(self, vertex: str) -> None:
        if vertex not in self._adj:
            raise GraphError(f"Vertex {vertex!r} is not in the graph.")

    # --------------------------------------------------- representations
    def adjacency_list(self) -> Dict[str, List[Tuple[str, float]]]:
        return {u: sorted(self._adj[u].items()) for u in self.vertices}

    def adjacency_matrix(self) -> Tuple[List[str], List[List[float]]]:
        """(labels, matrix). 0 on the diagonal, INF where there is no edge."""
        labels = self.vertices
        matrix = [[0 if r == c else self._adj[r].get(c, INF) for c in labels]
                  for r in labels]
        return labels, matrix

    def format_adjacency_list(self) -> str:
        return "\n".join(
            f"{u} -> " + (", ".join(f"{v}({fmt(w)})" for v, w in nbrs) or "-")
            for u, nbrs in self.adjacency_list().items())

    def format_adjacency_matrix(self) -> str:
        labels, matrix = self.adjacency_matrix()
        header = "    " + " ".join(f"{c:>3}" for c in labels)
        rows = [f"{lab:>3} " + " ".join(f"{('-' if x == INF else fmt(x)):>3}" for x in row)
                for lab, row in zip(labels, matrix)]
        return "\n".join([header] + rows) + "\n('-' means no direct edge)"

    # ----------------------------------------------------------- Dijkstra
    def dijkstra(self, source: str) -> DijkstraResult:
        """Shortest distances from *source* using a min-heap (O((V+E) log V))."""
        self._require(source)
        dist = {v: INF for v in self._adj}
        prev: Dict[str, Optional[str]] = {v: None for v in self._adj}
        dist[source] = 0
        heap = [(0, source)]            # ties broken alphabetically by vertex
        settled: List[str] = []
        done = set()
        steps: List[DijkstraStep] = []

        while heap:
            d, u = heapq.heappop(heap)
            if u in done:               # stale heap entry
                continue
            done.add(u)
            settled.append(u)
            relax = []
            for v, w in sorted(self._adj[u].items()):
                if v in done:
                    continue
                candidate = d + w
                updated = candidate < dist[v]
                relax.append((v, dist[v], candidate, updated))
                if updated:
                    dist[v] = candidate
                    prev[v] = u
                    heapq.heappush(heap, (candidate, v))
            steps.append(DijkstraStep(len(steps) + 1, u, d, relax,
                                      list(settled), {k: dist[k] for k in self.vertices}))
        return DijkstraResult(source, dist, prev, steps)

    def shortest_path(self, source: str, target: str) -> Tuple[List[str], float]:
        """(path, cost). Unreachable target gives ([], INF)."""
        self._require(target)
        result = self.dijkstra(source)
        return result.path_to(target), result.cost_to(target)

    def path_cost(self, path: List[str]) -> float:
        """Add up edge weights along *path*; raises if an edge is missing."""
        if not path:
            raise GraphError("The path is empty.")
        for vertex in path:
            self._require(vertex)
        total = 0
        for u, v in zip(path, path[1:]):
            if not self.has_edge(u, v):
                raise GraphError(f"There is no edge {u}-{v}.")
            total += self._adj[u][v]
        return total

    # --------------------------------------------------------------- Prim
    def prim(self, start: Optional[str] = None) -> MSTResult:
        """Minimum spanning tree (undirected graphs) grown from *start*."""
        if self.directed:
            raise GraphError("Prim's algorithm needs an undirected graph.")
        if not self._adj:
            raise GraphError("The graph has no vertices.")
        start = start if start is not None else self.vertices[0]
        self._require(start)

        in_tree = {start}
        heap = [(w, start, v) for v, w in self._adj[start].items()]
        heapq.heapify(heap)             # ordered by (weight, u, v)
        chosen: List[Tuple[str, str, float]] = []
        steps: List[PrimStep] = []
        total = 0
        while heap and len(in_tree) < len(self._adj):
            w, u, v = heapq.heappop(heap)
            if v in in_tree:            # would create a cycle
                continue
            in_tree.add(v)
            total += w
            chosen.append((u, v, w))
            steps.append(PrimStep(len(chosen), (u, v, w), total, sorted(in_tree)))
            for nxt, nw in self._adj[v].items():
                if nxt not in in_tree:
                    heapq.heappush(heap, (nw, v, nxt))
        return MSTResult(start, chosen, total, steps, len(in_tree) == len(self._adj))

    def is_connected(self) -> bool:
        if not self._adj:
            return True
        return all(d != INF for d in self.dijkstra(self.vertices[0]).distances.values())
