import time
from datetime import datetime

import cv2
from pynput.mouse import Controller
from visao import capturar

POSICAO_FIXA = (500, 400)   # de propósito: coordenada escrita no código

mouse = Controller()

print("Deixe o editor de texto cobrindo o ponto", POSICAO_FIXA)
time.sleep(3)

mouse.position = POSICAO_FIXA
time.sleep(0.5)

tela, monitor, fator = capturar()
px = int((POSICAO_FIXA[0] - monitor["left"]) * fator)
py = int((POSICAO_FIXA[1] - monitor["top"]) * fator)
recorte = tela[max(0, py - 60):py + 60, max(0, px - 150):px + 150]

arquivo = f"visto_{datetime.now():%H%M%S}.png"
cv2.imwrite(arquivo, recorte)
print("O robô viu isto no ponto fixo:", arquivo)
