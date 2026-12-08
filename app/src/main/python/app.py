import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import http.server, urllib.parse, os, json
from core import ask_ai, load_plugins, TOOLS_MAP, get_st
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/":
            self.send_response(200); self.end_headers(); self.wfile.write(open("hud.html","rb").read())
        elif u.path == "/manifest.json":
            self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(open("manifest.json","rb").read())
        elif u.path == "/get_st":
            d = get_st(); d["tools"] = list(TOOLS_MAP.keys())
            self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(json.dumps(d).encode())
        elif u.path == "/ask":
            q = urllib.parse.parse_qs(u.query).get("q",[""])[0]
            ans = "Reloaded!" if "reload" in q.lower() else ask_ai(q)
            if "reload" in q.lower(): load_plugins()
            if get_st().get("tts", True): os.system(f'termux-tts-speak "{ans.replace(chr(34), chr(39))}" &')
            self.send_response(200); self.end_headers(); self.wfile.write(ans.encode())
    def do_POST(self):
        if self.path == "/save_st":
            body = self.rfile.read(int(self.headers.get("Content-Length",0))).decode()
            open("settings.json","w").write(body)
            self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
print("READY 8080")
http.server.ThreadingHTTPServer(("0.0.0.0", 8080), H).serve_forever()
