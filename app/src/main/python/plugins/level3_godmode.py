import os, subprocess

MEM_FILE = "/data/data/com.termux/files/home/jarvis_friday/memory.txt"

def save_memory(fact: str):
    with open(MEM_FILE, "a") as f:
        f.write(fact + "\n")
    return "Yeh baat meri permanent memory me save ho gayi hai sir."

def recall_memory():
    if not os.path.exists(MEM_FILE):
        return "Abhi tak koi memory save nahi hai."
    return open(MEM_FILE).read()

def open_website_or_search(query: str):
    url = query if query.startswith("http") else f"https://google.com{query.replace(chr(32), chr(43))}"
    os.system(f"termux-open-url {chr(39)}{url}{chr(39)}")
    return f"{query} browser me khol diya gaya hai."

def run_dynamic_python(python_code: str):
    try:
        res = subprocess.check_output(["python", "-c", python_code], stderr=subprocess.STDOUT, timeout=5).decode()
        return f"Code result: {res}"
    except Exception as e:
        return f"Code error: {str(e)}"

TOOLS = {
    "save_memory": {"func": save_memory, "desc": "User ki koi zaroori baat, naam, tarikh ya chiz kahan rakhi hai use hamesha ke liye yaad rakhta hai", "params": {"fact": {"type": "STRING"}}},
    "recall_memory": {"func": recall_memory, "desc": "Purani yaad rakhi gayi baatein aur notes wapas padh kar batata hai"},
    "open_website_or_search": {"func": open_website_or_search, "desc": "Google search karta hai ya YouTube, Maps, koi bhi website mobile browser me kholta hai", "params": {"query": {"type": "STRING"}}},
    "run_dynamic_python": {"func": run_dynamic_python, "desc": "Level 3 Self-Coding: Kisi bhi naye kaam, math, data calculation ya naye feature ke liye khud Python code likh kar chalata hai", "params": {"python_code": {"type": "STRING"}}}
}
