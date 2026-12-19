import webbrowser
import time

import pyautogui

from config import (
    PAUSE_INITIAL,
    SYSTEM_LINK,
    PAUSE_LOADING,
    EMAIL_FIELD_POSITION,
    APP_EMAIL, APP_PASSWORD, PAUSE_FAST, CSV_FILE_PATH, FIRST_FIELD_REGISTER_POSITION,
)

pyautogui.FAILSAFE = True

def open_system_link():
    pyautogui.PAUSE = PAUSE_INITIAL

    webbrowser.open(SYSTEM_LINK)
    time.sleep(PAUSE_LOADING)

def log_in():
    pyautogui.leftClick(EMAIL_FIELD_POSITION)
    pyautogui.write(APP_EMAIL)
    pyautogui.press("tab")

    pyautogui.write(APP_PASSWORD)
    pyautogui.press("tab")

    pyautogui.press("enter")

FIELD_LIST = ["codigo", "marca", "tipo", "categoria", "preco_unitario", "custo", "obs"]

def register_product(product: dict[str, str]) -> None:
    pyautogui.PAUSE = PAUSE_FAST
    pyautogui.click(FIRST_FIELD_REGISTER_POSITION)

    for field in FIELD_LIST:
        valor = (product.get(field) or "").strip()
        if valor:
            pyautogui.write(valor)

        pyautogui.press("tab")

    pyautogui.press("enter")
    pyautogui.scroll(5000)