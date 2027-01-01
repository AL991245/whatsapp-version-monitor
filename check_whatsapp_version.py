import os
import json
import requests
读取 GitHub Secrets
SERVERCHAN_KEY = os.environ.get("SERVERCHAN_KEY", "").strip()
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
STATE_FILE = "last_version.json"
苹果 App Store 官方查询接口（WhatsApp iOS ID: 310633997）
API_URL = "https://itunes.apple.com/lookup?id=310633997&country=us"
def get_ios_version():
resp = requests.get(API_URL, timeout=15)
resp.raise_for_status()
data = resp.json()
if not data.get("results"):
raise RuntimeError("未查到 App Store 结果")
item = data["results"][0]
return item["version"], item.get("trackViewUrl", "https://apps.apple.com/us/app/whatsapp-messenger/id310633997")
def send_telegram(text):
if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
print("未配置 Telegram 密钥，跳过 Telegram 推送")
return
url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
r = requests.post(url, json={
"chat_id": TELEGRAM_CHAT_ID,
"text": text,
"disable_web_page_preview": True
}, timeout=15)
print(f"Telegram 推送结果: {r.status_code} {r.text}")
def send_serverchan(title, desp):
if not SERVERCHAN_KEY:
return
url = f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send"
r = requests.post(url, data={"title": title, "desp": desp}, timeout=15)
print(f"Server酱 推送结果: {r.status_code} {r.text}")
def main():
latest_version, app_url = get_ios_version()
last_version = ""
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        last_version = json.load(f).get("version", "")

print(f"当前检测到 iOS 版本: {latest_version} (上次记录: {last_version})")

if last_version != latest_version:
    if not last_version:
        print("首次运行，已记录版本号，不发送通知。")
    else:
        msg = f"WhatsApp iOS 有新版本：{latest_version}\n上次版本：{last_version}\n下载：{app_url}"
        print("版本已更新，通知已发送。")
        send_telegram(msg)
        send_serverchan("WhatsApp iOS 版本更新", msg)

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump({"version": latest_version, "url": app_url}, f, ensure_ascii=False, indent=2)
else:
    print("版本无变化，不发送通知。")
if name == "main":
main()
