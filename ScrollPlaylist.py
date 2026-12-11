from pathlib import Path
from playwright.sync_api import sync_playwright

STATE = Path(__file__).parent / "auth-state.json"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(storage_state=str(STATE))
    page = context.new_page()

    page.goto("https://open.spotify.com/collection/tracks")
    page.wait_for_load_state("networkidle")
    print("URL final:", page.url)


    # Hacer scroll hasta que el número de filas deje de aumentar

    #  Buscamos el contenedor (el viewport de OverlayScrollbars)

    parar = True
    filasTotales = 0
    filasAux = 0
    while parar:
        scroller = page.locator('#main-view').first

        # Ponemos el ratón encima del contenedor
        scroller.hover()

        # Giramos la rueda del ratón hacia abajo (3000 píxeles)
        page.mouse.wheel(0, 3000)

        # Esperamos a que React renderice
        page.wait_for_timeout(1000)
        filas_actuales = page.locator('[data-testid="more-button"]').count()
        filasAux = filasTotales
        filasTotales += filas_actuales
        print("filasTotales:", filasTotales)
        print("filasAux:", filasAux)
        if filasTotales == filasAux:
            parar = False
    page.wait_for_timeout(3000)
    browser.close()