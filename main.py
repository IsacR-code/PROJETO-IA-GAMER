import pyautogui
import time

# As coordenadas que você encontrou
x_sensor = 550

cor_obstaculo = (83, 83, 83) #Aqui estou definindo a cor dos inimigos.

print("O bot vai começar em 3 segundos... mude para a aba do jogo!") #Um print bobo para eu saber que está rodando.
time.sleep(3) # Apenas um time de três segundos.

try:
    while True:
        #O primeiro é para o cactos menores o segundo é para os maiores.
        if pyautogui.pixelMatchesColor(x_sensor, 410, cor_obstaculo, tolerance=25) or pyautogui.pixelMatchesColor(x_sensor, 385, cor_obstaculo, tolerance=25):
            pyautogui.press('space')
            print("Pulei!")
            time.sleep(0.4)
            
except KeyboardInterrupt:
    print("Bot desligado")