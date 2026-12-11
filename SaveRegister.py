from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://accounts.spotify.com/es/login?continue=https%3A%2F%2Fopen.spotify.com%2Fintl-es%2F")

    # Opción A: loguearte a mano en la ventana que se abre.
    # Opción B: rellenar el formulario por código:
    # page.fill("#usuario", "tu_usuario")
    # page.fill("#password", "tu_password")
    # page.click("button[type=submit]")

    # Espera a que el login termine de verdad (ajusta la URL/selector)
    page.wait_for_url("https://open.spotify.com/intl-es/**", timeout=120000)

    # Guarda el estado
    context.storage_state(path="./auth-state.json")
    browser.close()
    print("Estado guardado en auth-state.json")
    #Ver como automatizo y gestiono esto para mayor comodidad
    browser.close()