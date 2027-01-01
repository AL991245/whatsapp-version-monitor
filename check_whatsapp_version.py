import os, json, requests
SERVERCHAN_KEY = os.environ.get("SERVERCHAN_KEY", "").strip()
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
STATE_FILE = "last_version.json"
old = json.load(open(STATE_FILE, "r", encoding="utf-8")) if os.path.exists(STATE_FILE) else {}
old_versions = old.get("versions", {}) if isinstance(old.get("versions"), dict) else {}
new_versions = dict(old_versions)
1. WhatsApp 普通版
r1 = requests.get("https://itunes.apple.com/lookup?id=310633997&country=us", timeout=15)
r1.raise_for_status()
d1 = r1.json()
if d1.get("resultCount", 0) == 0: raise RuntimeError("No WhatsApp result")
v1 = d1["results"][0]["version"]
u1 = d1["results"][0].get("trackViewUrl", "https://apps.apple.com/us/app/whatsapp-messenger/id310633997")
prev1 = old_versions.get("WhatsApp", "")
new_versions["WhatsApp"] = v1
print(f"WhatsApp iOS: {v1} (last: {prev1})")
msg1 = f"WhatsApp iOS 有新版本: {v1}\n上次版本: {prev1}\n下载: {u1}"
if prev1 and prev1 != v1 and TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID: requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={"chat_id": TELEGRAM_CHAT_ID, "text": msg1, "disable_web_page_preview": True}, timeout=15); print("WhatsApp Telegram sent")
if prev1 and prev1 != v1 and SERVERCHAN_KEY: requests.post(f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send", data={"title": "WhatsApp iOS Update", "desp": msg1}, timeout=15)
2. WhatsApp Business 商业版
r2 = requests.get("https://itunes.apple.com/lookup?id=1386412985&country=us", timeout=15)
r2.raise_for_status()
d2 = r2.json()
if d2.get("resultCount", 0) == 0: raise RuntimeError("No WhatsApp Business result")
v2 = d2["results"][0]["version"]
u2 = d2["results"][0].get("trackViewUrl", "https://apps.apple.com/us/app/whatsapp-business/id1386412985")
prev2 = old_versions.get("WhatsApp Business", "")
new_versions["WhatsApp Business"] = v2
print(f"WhatsApp Business iOS: {v2} (last: {prev2})")
msg2 = f"WhatsApp Business iOS 有新版本: {v2}\n上次版本: {prev2}\n下载: {u2}"
if prev2 and prev2 != v2 and TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID: requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={"chat_id": TELEGRAM_CHAT_ID, "text": msg2, "disable_web_page_preview": True}, timeout=15); print("Business Telegram sent")
if prev2 and prev2 != v2 and SERVERCHAN_KEY: requests.post(f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send", data={"title": "WhatsApp Business iOS Update", "desp": msg2}, timeout=15)
if new_versions != old_versions: json.dump({"versions": new_versions}, open(STATE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2); print("last_version.json updated")
