import os, json, requests

SERVERCHAN_KEY = os.environ.get("SERVERCHAN_KEY", "").strip()
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

STATE_FILE = "last_version.json"
API_URL = "https://itunes.apple.com/lookup?id=310633997&country=us"

resp = requests.get(API_URL, timeout=15)
resp.raise_for_status()
data = resp.json()

if data.get("resultCount", 0) == 0 or not data.get("results"): raise RuntimeError("No results from App Store API")

item = data["results"][0]
latest_version = item["version"]
app_url = item.get("trackViewUrl", "https://apps.apple.com/us/app/whatsapp-messenger/id310633997")

last_version = json.load(open(STATE_FILE, "r", encoding="utf-8")).get("version", "") if os.path.exists(STATE_FILE) else ""

print(f"Current iOS version: {latest_version} (last: {last_version})")

is_changed = (last_version != "" and last_version != latest_version)
is_first = (last_version == "")
need_save = (last_version != latest_version)
msg = f"WhatsApp iOS new version: {latest_version}\nPrevious: {last_version}\nDownload: {app_url}"

if is_changed and TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID: r = requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={"chat_id": TELEGRAM_CHAT_ID, "text": msg, "disable_web_page_preview": True}, timeout=15); print(f"Telegram result: {r.status_code} {r.text}")
if is_changed and SERVERCHAN_KEY: r = requests.post(f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send", data={"title": "WhatsApp iOS Update", "desp": msg}, timeout=15); print(f"ServerChan result: {r.status_code}")
if is_changed: print("Version updated, notification sent.")
if is_first: print("First run, baseline recorded, no notification sent.")
if not need_save: print("No version change.")
if need_save: json.dump({"version": latest_version, "url": app_url}, open(STATE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
