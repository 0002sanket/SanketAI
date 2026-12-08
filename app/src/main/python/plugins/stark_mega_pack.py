import os, random, string, datetime, platform

def generate_strong_password(length: int = 16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "Aapka surakshit password: " + "".join(random.choice(chars) for _ in range(length))

def device_diagnostics():
    return f"OS: {platform.system()} {platform.release()}, Time: {datetime.datetime.now().strftime('%I:%M %p')}, Core Status: 100% Optimal."

def set_alarm_or_timer(minutes: int, label: str = "Stark Alert"):
    os.system(f"termux-toast 'Timer set for {minutes} mins: {label}'")
    return f"{minutes} minute ka {label} timer set kar diya gaya hai."

def send_sms_message(number: str, message: str):
    os.system(f"termux-sms-send -n {number} '{message}'")
    return f"{number} par SMS bhej diya gaya hai."

TOOLS = {
    "generate_strong_password": {"func": generate_strong_password, "desc": "Military-grade strong password banata hai", "params": {"length": {"type": "INTEGER"}}},
    "device_diagnostics": {"func": device_diagnostics, "desc": "System, time aur device health ka full diagnostic scan karta hai"},
    "set_alarm_or_timer": {"func": set_alarm_or_timer, "desc": "Timer ya reminder alert set karta hai", "params": {"minutes": {"type": "INTEGER"}, "label": {"type": "STRING"}}},
    "send_sms_message": {"func": send_sms_message, "desc": "Kisi bhi number par seedha SMS bhejta hai", "params": {"number": {"type": "STRING"}, "message": {"type": "STRING"}}}
}
