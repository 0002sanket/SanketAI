import os, json

def torch_control(state: str = "on"):
    os.system(f"termux-torch {state}")
    return f"Torch {state} kar di gayi hai."

def battery_status():
    data = json.loads(os.popen("termux-battery-status").read())
    return f"Battery {data.get('percentage')}% hai aur status {data.get('status')} hai."

def make_call(number: str):
    os.system(f"termux-telephony-call {number}")
    return f"{number} par call lagaya ja raha hai."

def show_notification(title: str, content: str):
    os.system(f'termux-notification -t "{title}" -c "{content}"')
    return "Screen par notification bhej diya gaya hai."

def vibrate_phone():
    os.system("termux-vibrate -d 500")
    return "Phone vibrate kar diya gaya hai."

TOOLS = {
    "torch_control": {
        "func": torch_control,
        "desc": "Mobile ki torch ya flashlight on ya off karta hai",
        "params": {"state": {"type": "STRING", "description": "on ya off"}}
    },
    "battery_status": {
        "func": battery_status,
        "desc": "Mobile ki battery percentage aur charging status batata hai"
    },
    "make_call": {
        "func": make_call,
        "desc": "Kisi bhi mobile number par phone call lagata hai",
        "params": {"number": {"type": "STRING", "description": "10 digit mobile number"}}
    },
    "show_notification": {
        "func": show_notification,
        "desc": "Mobile screen par smart alert ya notification dikhata hai",
        "params": {
            "title": {"type": "STRING"},
            "content": {"type": "STRING"}
        }
    },
    "vibrate_phone": {
        "func": vibrate_phone,
        "desc": "Phone ko vibrate karta hai"
    }
}
