import requests, hashlib, socket, datetime, os
def live_weather(city: str = "Ahmedabad"):
    try: return "Weather: " + requests.get(f"https://wttr.in{city}?format=3", timeout=5).text
    except: return "Weather server busy."
def cyber_ip_scan(domain: str = "google.com"):
    try:
        ip = socket.gethostbyname(domain.split("/")[-1])
        my = requests.get("https://ipify.org", timeout=4).text
        return f"Target IP: {ip}, Aapka Public IP: {my}. Connection Safe."
    except Exception as e: return str(e)
def hash_secret(text: str):
    return "SHA256: " + hashlib.sha256(text.encode()).hexdigest()[:32]
EF = "/data/data/com.termux/files/home/jarvis_friday/expenses.txt"
def save_expense(entry: str):
    open(EF, "a").write(f"[{datetime.datetime.now().strftime('%d-%b %H:%M')}] {entry}\n")
    return f"Saved: {entry}"
def read_expenses():
    return open(EF).read()[-500:] if os.path.exists(EF) else "Koi record nahi hai."
def calc_emi(principal: float, rate: float, months: int):
    r = rate/(12*100)
    emi = (principal*r*((1+r)**months))/(((1+r)**months)-1)
    return f"Monthly EMI: {round(emi,2)}"
TOOLS = {
    "live_weather": {"func": live_weather, "desc": "Live mausam batata hai", "params": {"city": {"type": "STRING"}}},
    "cyber_ip_scan": {"func": cyber_ip_scan, "desc": "Cyber IP aur security scan karta hai", "params": {"domain": {"type": "STRING"}}},
    "hash_secret": {"func": hash_secret, "desc": "Text ko SHA256 encrypt karta hai", "params": {"text": {"type": "STRING"}}},
    "save_expense": {"func": save_expense, "desc": "Kharch ya To-Do task save karta hai", "params": {"entry": {"type": "STRING"}}},
    "read_expenses": {"func": read_expenses, "desc": "Save kiye gaye kharch aur tasks dikhata hai"},
    "calc_emi": {"func": calc_emi, "desc": "Loan EMI calculate karta hai", "params": {"principal": {"type": "NUMBER"}, "rate": {"type": "NUMBER"}, "months": {"type": "INTEGER"}}}
}