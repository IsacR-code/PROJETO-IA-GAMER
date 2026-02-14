# 🦖 Dino Logic: Automação com Visão Computacional Simples

Este projeto é um bot desenvolvido em Python que utiliza a biblioteca `PyAutoGUI` para jogar o clássico jogo do Dinossauro do Chrome. Criado como parte dos meus estudos de automação e lógica de programação.

## 🚀 Desafios e Evolução
O projeto não foi apenas "fazer o Dino pular", mas sim entender como traduzir a percepção visual humana para lógica de código:
* **Mapeamento de Coordenadas:** Identificação de eixos X (distância) e Y (altura) para criar sensores de proximidade.
* **Lógica de Colisão:** Implementação de uma "parede de sensores" para detectar obstáculos de diferentes alturas (cactos grandes e pequenos).
* **Otimização de Performance:** Ajuste de latência (`time.sleep`) para compensar a aceleração progressiva do jogo.

## 🛠️ Ferramentas Utilizadas
* **Python:** Linguagem base.
* **PyAutoGUI:** Para captura de pixels na tela e simulação de comandos de teclado.
* **Pandas:** (Em implementação) Para registro e análise de recordes de pontuação.

## 📂 Organização do Projeto
* `main.py`: O núcleo da IA que executa o loop de jogo.
* `calibrador.py`: Uma ferramenta utilitária que criei para mapear coordenadas de pixels em qualquer resolução de tela.

## 📈 Resultados
Atualmente, a IA consegue atingir a marca de **600+ pontos** de forma consistente, superando reflexos humanos básicos através de calibragem fina dos sensores.

---
*Projeto em desenvolvimento por um estudante de Ciência da Computação (UFF) com foco em automação e futuras aplicações em simuladores como Stardew Valley.*