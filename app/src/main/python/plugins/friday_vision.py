import os, json, base64, requests
from config import API_KEY

def see_with_camera(question: str = "Is photo me kya dikh raha hai short me batao"):
    os.system("termux-camera-photo -c 0 /data/data/com.termux/files/home/jarvis_friday/cam.jpg")
    with open("/data/data/com.termux/files/home/jarvis_friday/cam.jpg", "rb") as f:
        img = base64.b64encode(f.read()).decode()
    d = chr(46)
    u = "https://generativelanguage" + d + "googleapis" + d + "com/v1beta/models/gemini-3" + d + "5-flash-lite:generateContent"
    pl = {"contents": [{"parts": [{"text": question}, {"inline_data": {"mime_type": "image/jpeg", "data": img}}]}]}
    r = requests.post(u, headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"}, json=pl).json()
    return r["candidates"][0]["content"]["parts"][0]["text"]

def wifi_info():
    return os.popen("termux-wifi-connectioninfo").read()

def set_volume(level: int):
    os.system(f"termux-volume music {level}")
    return f"Volume {level} par set kar diya gaya hai."

def clipboard_read():
    return f"Clipboard me yeh likha hai: {os.popen("termux-clipboard-get").read()}"

TOOLS = {
    "see_with_camera": {"func": see_with_camera, "desc": "Mobile ke camera se photo khinch kar samne wali chiz ya person ko dekhta aur pehchanta hai", "params": {"question": {"type": "STRING"}}},
    "wifi_info": {"func": wifi_info, "desc": "Mobile ke Wi-Fi network aur internet speed ki jankari deta hai"},
    "set_volume": {"func": set_volume, "desc": "Mobile ki awaaz ya volume kam ya zyada karta hai (0 se 15 tak)", "params": {"level": {"type": "INTEGER"}}},
    "clipboard_read": {"func": clipboard_read, "desc": "Mobile me copy ki gayi chiz ko padh kar sunata hai"}
}
