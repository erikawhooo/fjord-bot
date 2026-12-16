import requests
from playwright.sync_api import sync_playwright

NTFY_TOPIC = "fjord_sausalito_alerts_9921"
URLS = {
    "Private Session": "https://fjord.try.be/items/69aaef3a26a9ebfdf6006c6b/private-session",
    "Shared Session": "https://fjord.try.be/",
}

def send_alert(title, message, url):
    requests.post(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=message.encode("utf-8"),
        headers={"Title": title, "Click": url, "Priority": "high"}
    )

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    for session_type, url in URLS.items():
        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(3000)
        content = page.inner_text("body")
        if "Add to basket" in content or "Select time" in content:
            send_alert(f"Fjord {session_type} Open!", "A spot opened up on Fjord Sausalito.", url)
    browser.close()
