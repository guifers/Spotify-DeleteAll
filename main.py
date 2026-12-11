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

    canciones_totales_contenedor = page.locator('[data-encore-id="typeListItem"]').count()
    print(canciones_totales_contenedor)
    # Hacer scroll hasta que el número de filas deje de aumentar

    # 1. Buscamos el contenedor (el viewport de OverlayScrollbars)
    #NO HACE FALTA SCROLLEAR, PORQUE AL ELIMINAR LA 1 LA 2 OCUPA SU POSICION
    #ENTONCES BASTA CON COGER SIEMPRE LA PRIMERA
    parar = True
    filasTotales = 0
    filasAux = 0
    while parar:
        # Filas actuales renderizadas
        filas_actuales = page.locator('[data-testid="tracklist-row"]')
        filas_actualesCount = filas_actuales.count()


        for i in range(filas_actualesCount):
            filaActual = filas_actuales.nth(i)
            numeroFila = filaActual.locator('[data-encore-id="text"]').first.inner_text()


            #print("Comparo fila ", numeroFila, "con el aux", filasAux)
            if int(numeroFila) < int(filasAux):
                #Como el loop reinicia el numero de fila del ultimo scroll, si he llegado al ultimo scroll y se carga la primera cancion del scroll en comparacion con la ultima ya cargada hay que parar
                #print("entro en parar)")
                parar = False
            filasAux = int(numeroFila)

            textoCancion = filaActual.locator('[data-encore-id="text"]').nth(1).inner_text()
            #la cancion no la va a coger porque no esta al mismo nivel del resto de los
            #data-encore-id="text de la fila actual del bucle, esta dentro de un <a>
            textoArtista = filaActual.locator('[data-encore-id="text"]').nth(3).inner_text()
            if len(textoArtista) == 0: #Para algunos artistas viene en otro formato, un <a> con uno o varios artistas
                #print("aqui no encontre")
                textoArtista2 = filaActual.locator('[href^="/intl-es/artist/"]')
                textos = ""
                for i in range(textoArtista2.count()):
                    textoArtista += textoArtista2.nth(i).inner_text() + ","
                    #print(textos)
            #data-testid="internal-track-link"
            if textoArtista[len(textoArtista) - 1] == ",": #Quito las comas que pudieran haber quedado residuales
                textoArtista = list(textoArtista)
                textoArtista[len(textoArtista) - 1] = ""
                textoArtista = "".join(textoArtista)
            print("Eliminando cancion número " + numeroFila)
            #print("longitud" , len(textoArtista))
            print("Canción " + textoCancion + " del artista/grupo " + textoArtista)
            botonMas = filaActual.locator('[data-testid="more-button"]')
            # print("boton mas es", botonMas.count())
            botonMas.click()
            page.wait_for_timeout(500)

            menuCancion = page.locator('[data-encore-id="menu"]')
            print("Cantidad de menucancion", menuCancion.count())
            page.wait_for_timeout(500)
            botonesEliminarCancion = menuCancion.locator('[data-encore-id="menuRow"]')
            page.wait_for_timeout(500)
            print("Cantidad de botonesEliminarCancion", botonesEliminarCancion.count())
            todos_los_textos = botonesEliminarCancion.all_inner_texts()
            page.wait_for_timeout(500) #Hay que esperar, si no, no carga correctamente el DOM y aparece "Añadir" en vez de quitar, El DOM no ha sincronizado el estado
            print("todo",todos_los_textos)
            #botonEliminarCancion.click()
            botonEliminarCancion = ""
            textoBotonesEliminarCancion = botonesEliminarCancion.locator('[data-encore-id="text"]')
            page.wait_for_timeout(500)

            #Podria cogerla por la posicion 2, pero localizo la que tiene el texto eliminar
            for i in range(botonesEliminarCancion.count()):
                print("Boton texto:", botonesEliminarCancion.nth(i).inner_text())
                page.wait_for_timeout(500)
                if "Eliminar" in botonesEliminarCancion.nth(i).inner_text():
                    print("Seleccionado el", botonesEliminarCancion.nth(i).inner_text())
                    page.wait_for_timeout(500)

                    botonEliminarCancion = botonesEliminarCancion.nth(i)

                    print("Cantidad de botonEliminarCancion", botonEliminarCancion.count())
                    page.wait_for_timeout(1000)

            if botonEliminarCancion.count() == 0:
                print("No se pudo eliminar la cancion")
            else:
                botonEliminarCancion.click()
                print("Cancion eliminada")
                page.wait_for_timeout(500)


        #fila = page.locator('[data-testid="tracklist-row"]').first
        #textoFila = fila.locator('[data-encore-id="text"]').first.inner_text()
        #print(textoFila)
        filasTotales += filas_actualesCount
        # top-links
        #print("filasTotales:", filasTotales)
        #page.wait_for_timeout(500)
        #scroller = page.locator('#main-view').first

        # Ponemos el ratón encima del contenedor
        #scroller.hover()

        # Giramos la rueda del ratón hacia abajo (3000 píxeles)
        #page.mouse.wheel(0, 3000)

        # Esperamos a que React renderice
        #page.wait_for_timeout(1000)
        

    page.wait_for_timeout(3000)
    browser.close()