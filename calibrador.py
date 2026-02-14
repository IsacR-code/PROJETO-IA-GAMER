import pyautogui
import time

print("Mova o mouse sobre os elementos do jogo para descobrir as coordenadas.")
print("Pressione CTRL+C no terminal para parar.")

try:
    while True:
        # Serve para pegar a posição atual do mouse
        x, y = pyautogui.position()
        
        # Pega a cor (RGB) desse ponto exato
        cor = pyautogui.pixel(x, y)
        
        print(f"X: {x} | Y: {y} | Cor RGB: {cor}    ", end="\r")
        
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nBusca finalizada.")