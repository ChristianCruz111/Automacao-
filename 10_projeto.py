"""Projeto final: robô com plano B em cadeia e tecla de emergência (Esc)."""
import platform
import threading
import time
from datetime import datetime

import cv2
from pynput import keyboard
from pynput.keyboard import Controller, Key
from pynput.mouse import Button
from pynput.mouse import Controller as Mouse

from visao import (
    capturar,
    esperar_e_localizar,
    localizar_multiescala,
    posicao_por_indicacao,
)

# No macOS os atalhos usam Cmd; no Windows/Linux, Ctrl
TECLA_ATALHO = Key.cmd if platform.system() == "Darwin" else Key.ctrl

teclado = Controller()
mouse = Mouse()
parar = threading.Event()

ouvinte = keyboard.GlobalHotKeys({"<esc>": parar.set})
ouvinte.start()

print("Deixe o editor visível. Começando em 5 segundos... (Esc para parar)")
time.sleep(5)

posicao = None

# 1) OpenCV, escala única
achou = esperar_e_localizar("referencia.png", limiar=0.85, timeout=4, parar=parar)
metodo = "OpenCV (escala única)"

# 2) OpenCV, multiescala
if achou is None and not parar.is_set():
    achou = esperar_e_localizar(
        "referencia.png", limiar=0.80, timeout=4, parar=parar,
        funcao=localizar_multiescala,
    )
    metodo = "OpenCV (multiescala)"

if achou is not None:
    posicao = achou[:2]
    print(f"Alvo achado por {metodo}, similaridade {achou[2]:.2f}.")
# 3) Indicação humana
elif not parar.is_set():
    print("Não achei pela imagem. Leve o mouse até o editor e aperte F8.")
    posicao = posicao_por_indicacao(parar=parar)

# Ação
if posicao is not None and not parar.is_set():
    mouse.position = posicao
    time.sleep(0.5)
    mouse.click(Button.left, 1)
    time.sleep(0.5)

    teclado.type(f"Relatório automático - {datetime.now():%d/%m/%Y %H:%M}")
    teclado.tap(Key.enter)

    for i in range(1, 6):
        if parar.is_set():
            break
        teclado.type(f"{i}. Linha escrita pelo robô")
        teclado.tap(Key.enter)
        time.sleep(0.4)

    if not parar.is_set():
        with teclado.pressed(TECLA_ATALHO):
            teclado.tap("a")
        with teclado.pressed(TECLA_ATALHO):
            teclado.tap("c")

        tela, _, _ = capturar()
        cv2.imwrite("resultado.png", tela)
        print("Concluído. Captura salva em resultado.png")

if parar.is_set():
    print("Interrompido pela tecla Esc.")

ouvinte.stop()
print("Fim.")
