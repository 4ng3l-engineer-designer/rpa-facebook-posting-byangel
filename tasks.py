from robocorp.tasks import task
from robocorp import browser
from playwright.sync_api import Page
from pathlib import Path
import os

from config import SEARCH_KEYWORD, POST_TEXT, IMAGE_PATH, MAX_GROUPS


@task
def publicar_en_grupos_facebook():
    browser.configure(
        slowmo=300,
        headless=False
    )

    os.makedirs("output/screenshots", exist_ok=True)

    open_facebook()
    login_manual()

    grupos = buscar_grupos()
    publicar_en_grupos(grupos)


def open_facebook():
    browser.goto("https://www.facebook.com")
    browser.page().wait_for_timeout(5000)


def login_manual():
    page = browser.page()
    print("INICIA SESION MANUALMENTE EN FACEBOOK")
    print("Tienes 90 segundos para completar el login")
    page.wait_for_timeout(90000)


def buscar_grupos():
    page = browser.page()

    page.locator("input[aria-label='Buscar en Facebook']").click()
    page.keyboard.type(SEARCH_KEYWORD, delay=50)
    page.keyboard.press("Enter")
    page.wait_for_timeout(8000)

    grupos = []
    enlaces = page.locator("a[href*='/groups/']").all()

    for g in enlaces:
        href = g.get_attribute("href")

        #Filtro clave: solo grupos reales de facebook
        if(
            href and href.startswith("https://www.facebook.com/groups/")
            and len(href.split("/"))>5
        ):
            grupos.append(href.split("?")[0])
        if len(grupos) >= MAX_GROUPS:
            break

    print(f"Grupo encontrados:{len(grupos)}")
    return grupos

def publicar_en_grupos(grupos):
    page = browser.page()

    for i, grupo in enumerate(grupos, start=1):
        try:
            publicar_en_grupo(page, grupo, i)
        except Exception as e:
            print(f"[ERROR] Grupo {grupo}: {e}")


def publicar_en_grupo(page: Page, group_url: str, index: int):
    print(f"Entrando al grupo {index}: {group_url}")
    page.goto(group_url)
    page.wait_for_timeout(7000)

    #  CLICK EN "ESCRIBE ALGO..."
    escribir_algo = page.locator("span:has-text('Escribe algo')").first
    escribir_algo.wait_for(timeout=60000)
    escribir_algo.click()
    page.wait_for_timeout(4000)

    # FORM DE "CREAR PUBLICACIÓN" (ANTI STRICT MODE)
    dialog = page.get_by_role("dialog", name="Crear publicación").first
    dialog.wait_for(state="visible", timeout=15000)

    # ESCRIBIR TEXTO DESDE config.py
    editor = dialog.locator("div[contenteditable='true']").first
    editor.click()
    editor.fill(POST_TEXT)
    page.wait_for_timeout(2000)

    # SUBIR IMAGEN (FORMA CORRECTA)
    image_path = Path(IMAGE_PATH).resolve()
    dialog.locator("input[type='file']").set_input_files(str(image_path))
    page.wait_for_timeout(6000)

    # PUBLICAR
    dialog.get_by_role("button", name="Publicar").click()
    page.wait_for_timeout(7000)

    page.wait_for_timeout(8000)

    # SCREENSHOT
    screenshot = f"output/screenshots/grupo_{index}.png"
    page.screenshot(path=screenshot, full_page=True)

    print(f"PUBLICACION REALIZADA EN GRUPO {index}")
