import pyautogui
import time
import pandas as pd #para criar os dataframes.
from datetime import datetime #para pegar o horário exato do pc.
import os

# As coordenadas encontradas pelo calibrador.
x_sensor = 550
# Coordenadas do botão de reiniciar (Game Over) para a versão oficial
x_game_over = 482
y_game_over = 295

cor_obstaculo = (83, 83, 83) #Aqui estou definindo a cor dos inimigos.

# Função para salvar os dados: Ela monta um dicionário com a data atual, a pontuação e a configuração usada no momento.
def salvar_resultado(pontos):
    # Garante que o arquivo seja criado na mesma pasta do script.
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    arquivo = os.path.join(diretorio_atual, 'recordes_dino.csv')
    
    novos_dados = {
        'Data': [datetime.now().strftime("%d/%m/%Y %H:%M:%S")], #aqui ele puxa a data e hora do computador.
        'Pontuacao': [pontos],
        'Configuracao': ['Sensor Unico Y=253']
    }
    
    df_novo = pd.DataFrame(novos_dados)

    # Checa se o arquivo já existe, então anexa. Se não, cria um novo.
    if os.path.exists(arquivo):
        df_antigo = pd.read_csv(arquivo)
        df_final = pd.concat([df_antigo, df_novo], ignore_index=True)
    else:
        df_final = df_novo

    df_final.to_csv(arquivo, index=False)
    print(f"\n✅ Resultado de {pontos} pontos salvo em {arquivo}!")

print("O bot vai começar em 3 segundos... mude para a aba do jogo!") #Um print bobo para eu saber que está rodando.
time.sleep(3) # Apenas um time de três segundos.

try:
    print("MODO DE TESTE ATIVADO: O bot vai rodar por 10 segundos e parar sozinho.")
    tempo_limite = time.time() + 10  # Define o fim para daqui a 10 segundos

    while time.time() < tempo_limite:
        
        if pyautogui.pixelMatchesColor(x_sensor, 253, cor_obstaculo, tolerance=25):
            pyautogui.press('space')
            print("Pulei!")  
            time.sleep(0.4)
    
    # FORÇANDO A SAÍDA APÓS 10 SEGUNDOS
    print("\n--- Tempo esgotado! Testando o salvamento... ---")
    score = pyautogui.prompt("O teste acabou! Digite qualquer número para criar o CSV:")
    if score and score.isdigit():
        salvar_resultado(int(score))

except KeyboardInterrupt:
    print("\n--- Treinamento Encerrado Manualmente ---")

print("Programa finalizado.")

print("Programa finalizado.")