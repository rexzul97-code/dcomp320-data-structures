"""Make a navy QR code PNG:  python docs/make_qr.py https://github.com/you/repo docs/qr_github.png
(needs:  python -m pip install segno)"""
import sys
import segno

url, out = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "qr.png"
segno.make(url, error="m").save(out, scale=20, border=2, dark="#0A2342", light="#FFFFFF")
print("saved", out)
