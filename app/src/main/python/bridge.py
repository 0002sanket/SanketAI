import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from core import ask_ai, load_plugins, TOOLS_MAP, get_st

def handle_ask(q):
    if "reload" in q.lower():
        load_plugins()
        return "Plugins reloaded, Sir!"
    return ask_ai(q)

def handle_get_st():
    d = get_st()
    d["tools"] = list(TOOLS_MAP.keys())
    return json.dumps(d)

def handle_save_st(body):
    with open("settings.json", "w") as f:
        f.write(body)
    return "OK"

def get_html():
    return open("hud.html", "r", encoding="utf-8").read()
