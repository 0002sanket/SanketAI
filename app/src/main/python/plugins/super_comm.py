import os, json, urllib.parse
def send_whatsapp(phone: str, message: str):
    c = phone.replace("+","").replace(" ","")
    if len(c)==10: c = "91"+c
    os.system(f"termux-open-url https://wa.me{c}?text={urllib.parse.quote(message)}")
    return f"WhatsApp message {phone} ke liye khol diya gaya hai."
def search_contact(name: str):
    try:
        cs = json.loads(os.popen("termux-contact-list").read())
        m = [f"{x.get('name')}: {x.get('number')}" for x in cs if name.lower() in x.get("name","").lower()]
        return "\n".join(m[:5]) if m else "Contact nahi mila."
    except: return "Contacts permission allow karein."
def open_maps(place: str):
    os.system(f"termux-open-url https://google.com{urllib.parse.quote(place)}")
    return f"Maps par {place} khol diya gaya hai."
def set_brightness(level: int):
    os.system(f"termux-brightness {max(0,min(255,level))}")
    return f"Brightness {level} set ho gayi."
def emergency_sos():
    os.system("termux-torch on && termux-vibrate -d 1500")
    return "EMERGENCY SOS ACTIVATED!"
TOOLS = {
    "send_whatsapp": {"func": send_whatsapp, "desc": "WhatsApp message bhejta hai", "params": {"phone": {"type": "STRING"}, "message": {"type": "STRING"}}},
    "search_contact": {"func": search_contact, "desc": "Contacts me number dhundhta hai", "params": {"name": {"type": "STRING"}}},
    "open_maps": {"func": open_maps, "desc": "Google Maps me rasta kholta hai", "params": {"place": {"type": "STRING"}}},
    "set_brightness": {"func": set_brightness, "desc": "Screen brightness control karta hai (0-255)", "params": {"level": {"type": "INTEGER"}}},
    "emergency_sos": {"func": emergency_sos, "desc": "SOS emergency alert chalu karta hai"}
}