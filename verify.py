"""Verify the starred-repositories page over HTTP. No third-party dependencies."""
import json
import socketserver
import threading
import urllib.request
from http.server import SimpleHTTPRequestHandler


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


with socketserver.TCPServer(("127.0.0.1", 0), QuietHandler) as server:
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{port}"

    html = urllib.request.urlopen(f"{base}/index.html").read().decode("utf-8")
    events = json.load(urllib.request.urlopen(f"{base}/events.json"))

    assert 'id="starred"' in html, "缺少 #starred 挂载点"
    assert 'src="script.js"' in html, "未引入 script.js"
    assert 'href="style.css"' in html, "未引入 style.css"
    assert len(events) == 3, f"期望 3 条数据，实际 {len(events)} 条"

    print("PASS: 页面结构与数据均正常")
    server.shutdown()
