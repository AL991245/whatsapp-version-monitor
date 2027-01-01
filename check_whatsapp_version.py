import os
import json
import requests
SERVERCHAN_KEY = os.environ.get("SERVERCHAN_KEY", "").strip()
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
STATE_FILE = "last_version.json"
Apple App Store Lookup API (WhatsApp iOS ID: 310633997)
API_URL = "https://itunes.apple.com/lookup?id=310633997&country=us"
def get_ios_version():
resp = requests.get(API_URL, timeout=15)
resp.raise_for_status()
data = resp.json()
if not data.get("results"):
raise RuntimeError("No results from App Store API")
item = data["results"][0]
return item["version"], item.get("trackViewUrl", "https://apps.apple.com/us/app/whatsapp-messenger/id310633997")
def send_telegram(text):
if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
print("Telegram secrets not configured, skipping.")
return
url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
r = requests.post(url, json={
"chat_id": TELEGRAM_CHAT_ID,
"text": text,
"disable_web_page_preview": True
}, timeout=15)
print(f"Telegram result: {r.status_code} {r.text}")
def send_serverchan(title, desp):
if not SERVERCHAN_KEY:
return
url = f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send"
r = requests.post(url, data={"title": title, "desp": desp}, timeout=15)
print(f"ServerChan result: {r.status_code} {r.text}")
def main():
latest_version, app_url = get_ios_version()
last_version = ""
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        last_version = json.load(f).get("version", "")

print(f"Current iOS version: {latest_version} (last: {last_version})")

if last_version != latest_version:
    if not last_version:
        print("First run, version recorded, no notification sent.")
    else:
        msg = f"WhatsApp iOS new version: {latest_version}\nPrevious: {last_version}\nDownload: {app_url}"
        print("Version updated, notification sent.")
        send_telegram(msg)
        send_serverchan("WhatsApp iOS Update", msg)

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump({"version": latest_version, "url": app_url}, f, ensure_ascii=False, indent=2)
else:
    print("No version change.")
if name == "main":
main()
