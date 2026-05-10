import requests
import time

BOT_TOKEN = "8650153351:AAEzQN0VMreW8u6Hziu8ZH00sg_Wj_G0X0A"
CHAT_ID = "5229022136"

ZAMALEK_NAMES = [
    "الزمالك", "نادى الزمالك", "نادي الزمالك",
    "Zamalek", "Zamalek SC", "Zamalek FC",
    "AL Zamalek", "Al-Zamalek", "zamalek"
]

seen = set()

def send(text):
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text})

def is_zamalek(name):
    name_
