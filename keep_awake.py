"""Sugam Carriers Voice LR - Streamlit app ko jagaaye rakhta hai.
GitHub Actions har 4 ghante chalata hai (.github/workflows/keep_awake.yml).
App so gayi ho to "Yes, get this app back up!" button daba kar jagaata hai."""
import os, sys, time
from playwright.sync_api import sync_playwright

URL = os.environ.get("APP_URL", "https://sugam-carrier.streamlit.app").rstrip("/") + "/"

def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=90_000)
        time.sleep(8)
        woke = False
        for fr in [page] + list(page.frames):
            try:
                btn = fr.get_by_role("button", name="Yes, get this app back up")
                if btn.count():
                    btn.first.click(); woke = True
                    break
            except Exception:
                pass
        if woke:
            print("App so rahi thi - jaga di. 60 second ruk rahe hain...")
            time.sleep(60)
        else:
            print("App pehle se jagi hui hai.")
        print("Title:", page.title())
        b.close()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
        sys.exit(1)
