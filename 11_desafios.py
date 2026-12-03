"""Desafios extras do projeto final.

1. Repete o relatório 3 vezes, com intervalo de 2 s, reencontrando o alvo a cada vez.
2. Marca o alvo achado com cv2.rectangle dentro do resultado.png.
3. Acha várias ocorrências da referência com np.where(res >= limiar) e clica em cada uma.

Esc para tudo, a qualquer momento.
"""
import threading
import time
from datetime import datetime

import cv2
import numpy as np
from pynput import keyboard
from pynput.keyboard import Controller, Key
from pynput.mouse import Button
from pynput.mouse import Controller as Mouse

from visao import capturar, esperar_e_localizar, localizar_multiescala

REFERENCIA = "referencia.png"
LIMIAR = 0.85

teclado = Controller()
mouse = Mouse()
parar = threading.Event()
ouvinte = keyboard.GlobalHotKeys({"<esc>": parar.set})
ouvinte.start()


def achar_alvo():
    """Plano A (escala única) e plano B (multiescala)."""
    achou = esperar_e_localizar(REFERENCIA, limiar=LIMIAR, timeout=4, parar=parar)
    if achou is None and not parar.is_set():
        achou = esperar_e_localizar(REFERENCIA, limiar=0.80, timeout=4, parar=parar,
                                    funcao=localizar_multiescala)
    return achou


def todas_ocorrencias(limiar=LIMIAR):
    """Desafio 3: devolve o centro (em coordenadas do mouse) de cada ocorrência."""
    ref = cv2.imread(REFERENCIA)
    tela, monitor, fator = capturar()
    res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
    altura, largura = ref.shape[:2]

    ys, xs = np.where(res >= limiar)
    pontos = []
    for x, y in zip(xs, ys):
        # descarta achados vizinhos do mesmo alvo
        if any(abs(x - px) < largura // 2 and abs(y - py) < altura // 2 for px, py in pontos):
            continue
        pontos.append((x, y))

    return [
        (int(monitor["left"] + (x + largura / 2) / fator),
         int(monitor["top"] + (y + altura / 2) / fator))
        for x, y in pontos
    ]


print("Deixe o editor visível. Começando em 5 segundos... (Esc para parar)")
time.sleep(5)

# Desafio 1: três relatórios, reencontrando o alvo a cada vez
for rodada in range(1, 4):
    if parar.is_set():
        break
    achou = achar_alvo()
    if achou is None:
        print(f"Rodada {rodada}: alvo não encontrado.")
        continue

    x, y, sim = achou
    print(f"Rodada {rodada}: alvo em ({x}, {y}), similaridade {sim:.2f}")
    mouse.position = (x, y)
    time.sleep(0.5)
    mouse.click(Button.left, 1)
    time.sleep(0.5)

    teclado.type(f"Relatório {rodada} - {datetime.now():%d/%m/%Y %H:%M:%S}")
    teclado.tap(Key.enter)
    time.sleep(2)

# Desafio 2: marcar o alvo no resultado.png
if not parar.is_set():
    ref = cv2.imread(REFERENCIA)
    tela, _, _ = capturar()
    res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
    _, sim, _, canto = cv2.minMaxLoc(res)
    altura, largura = ref.shape[:2]
    cv2.rectangle(tela, canto, (canto[0] + largura, canto[1] + altura), (0, 255, 0), 3)
    cv2.imwrite("resultado.png", tela)
    print(f"resultado.png salvo com o alvo marcado (similaridade {sim:.2f}).")

# Desafio 3: clicar em cada ocorrência
if not parar.is_set():
    pontos = todas_ocorrencias()
    print(f"{len(pontos)} ocorrência(s) encontrada(s).")
    for x, y in pontos:
        if parar.is_set():
            break
        mouse.position = (x, y)
        time.sleep(0.3)
        mouse.click(Button.left, 1)
        time.sleep(0.5)

ouvinte.stop()
print("Interrompido pela tecla Esc." if parar.is_set() else "Fim.")
