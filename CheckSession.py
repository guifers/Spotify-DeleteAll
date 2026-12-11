from pathlib import Path
from playwright.sync_api import sync_playwright

STATE = Path(__file__).parent / "auth-state.json"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(storage_state=str(STATE))
    page = context.new_page()

    page.goto("https://open.spotify.com/")
    page.wait_for_load_state("networkidle")
    print("URL final:", page.url)

    try:
        page.locator('[data-testid="user-widget-link"]').wait_for(timeout=10000)
        print("Sesión activa: veo el widget de usuario")
    except Exception:
        print("Pues no veo el widget de usuario")

    page.wait_for_timeout(3000)
    browser.close()