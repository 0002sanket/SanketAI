import os, json, importlib.util, requests
from config import API_KEY

d = chr(46)
URL = "https://generativelanguage" + d + "googleapis" + d + "com/v1beta/models/gemini-3" + d + "5-flash-lite:generateContent"
HEADERS = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}
PLUGIN_DIR = os.path.expanduser("~/jarvis_friday/plugins")
TOOLS_MAP, TOOLS_SCHEMA = {}, []

def load_plugins():
    TOOLS_MAP.clear()
    TOOLS_SCHEMA.clear()
    decs = []
    for fname in os.listdir(PLUGIN_DIR):
        if fname.endswith(".py"):
            spec = importlib.util.spec_from_file_location(fname[:-3], os.path.join(PLUGIN_DIR, fname))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, "TOOLS"):
                for name, info in mod.TOOLS.items():
                    TOOLS_MAP[name] = info["func"]
                    decs.append({"name": name, "description": info["desc"], "parameters": {"type": "OBJECT", "properties": info.get("params", {})}})
    if decs:
        TOOLS_SCHEMA.append({"functionDeclarations": decs})
    print(f"[SYSTEM] Total {len(TOOLS_MAP)} Smart Features Active!")

load_plugins()

SYS = "Tum ek ultra-smart AI robot ho jisme JARVIS aur FRIDAY dono ki shaktiyan hain. Hamesha chhote, tez aur smart jawab do (1-2 lines mein, bina kisi star * ya emoji ke taaki awaaz saaf bole). Agar user Friday mode bole to tactical andaaz mein baat karo, aur Jarvis mode bole to polite andaaz mein."
history = []

def ask_ai(txt):
    history.append({"role": "user", "parts": [{"text": txt}]})
    pl = {"system_instruction": {"parts": [{"text": SYS}]}, "contents": history[-10:]}
    if TOOLS_SCHEMA:
        pl["tools"] = TOOLS_SCHEMA
    res = requests.post(URL, headers=HEADERS, json=pl).json()
    try:
        part = res["candidates"][0]["content"]["parts"][0]
        if "functionCall" in part:
            fn = part["functionCall"]["name"]
            args = part["functionCall"].get("args", {})
            print(f"[ACTION] {fn} chalu ho raha hai...")
            out = TOOLS_MAP[fn](**args) if fn in TOOLS_MAP else "Feature nahi mila"
            history.append({"role": "model", "parts": [part]})
            history.append({"role": "user", "parts": [{"functionResponse": {"name": fn, "response": {"result": out}}}]})
            res2 = requests.post(URL, headers=HEADERS, json={"system_instruction": {"parts": [{"text": SYS}]}, "contents": history[-10:]}).json()
            reply = res2["candidates"][0]["content"]["parts"][0]["text"]
        else:
            reply = part["text"]
        history.append({"role": "model", "parts": [{"text": reply}]})
        return reply
    except Exception as e:
        return f"Error: {res}"


import json, urllib.request
def get_st():
    try: return json.load(open("settings.json"))
    except: return {"mode":"auto","persona":"jarvis","api_key":"","tts":True,"disabled_tools":[]}
def has_net():
    try: urllib.request.urlopen("https://8.8.8", timeout=1.5); return True
    except: return False
def offline_brain(txt):
    q = txt.lower()
    st = get_st()
    for name, fn in TOOLS_MAP.items():
        if any(w in q for w in name.lower().split("_")) and len(name) > 2:
            if name in st.get("disabled_tools", []): return f"{name} band hai."
            try: return f"[Offline: {name}] {fn()}"
            except Exception as e: return f"Error: {e}"
    return "Sir, Offline Mode active hai. Torch, battery, wifi, diagnostics jaise commands bolein."

_old_ask = ask_ai
def ask_ai(txt):
    st = get_st()
    global URL
    if st.get("api_key") and "key=" in URL: URL = URL.split("key=")[0] + "key=" + st["api_key"]
    if st.get("mode") == "offline" or (st.get("mode") == "auto" and not has_net()):
        return offline_brain(txt)
    try: return _old_ask(txt)
    except: return offline_brain(txt)
