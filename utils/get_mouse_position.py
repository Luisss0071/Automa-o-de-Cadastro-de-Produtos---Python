import time
import pyautogui

def get_mouse_position():
    print("Posicione o mouse onde você quer pegar a posição.")
    time.sleep(5)
    print(pyautogui.position())
get_mouse_position()
