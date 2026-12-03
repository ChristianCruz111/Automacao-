"""Técnicas de localização de elementos na tela, uma por limitação."""
import threading
import time

import cv2
import mss
import numpy as np


def capturar(monitor_idx=1):
    """Captura o monitor. Devolve (imagem BGR, dados do monitor, fator de escala)."""
    with mss.mss() as sct:
        monitor = sct.monitors[monitor_idx]
        captura = sct.grab(monitor)
        imagem = cv2.cvtColor(np.array(captura), cv2.COLOR_BGRA2BGR)   # BGRA -> BGR
    fator = imagem.shape[1] / monitor["width"]      # largura da captura / largura do monitor
    return imagem, monitor, fator


def _centro(monitor, fator, canto, largura, altura):
    """Do canto achado ao ponto de clique: centro do alvo, em coordenadas do mouse."""
    x = monitor["left"] + (canto[0] + largura / 2) / fator
    y = monitor["top"] + (canto[1] + altura / 2) / fator
    return int(x), int(y)


# Cenário 1: posição por indicação ------------------------------------------
def posicao_por_indicacao(tecla="<f8>", parar=None):
    """Espera o usuário posicionar o mouse e apertar a tecla. Devolve (x, y) ou None."""
    from pynput import keyboard
    from pynput.mouse import Controller

    mouse = Controller()
    pronto = threading.Event()
    escolhida = {}

    def marcar():
        escolhida["xy"] = mouse.position
        pronto.set()

    with keyboard.GlobalHotKeys({tecla: marcar}):
        while not pronto.wait(0.2):
            if parar is not None and parar.is_set():
                return None
    return escolhida["xy"]


# Cenário 3: template matching -----------------------------------------------
def localizar(referencia, limiar=0.85, monitor_idx=1):
    """Procura a imagem na tela. Devolve (x, y, sim) ou None."""
    ref = cv2.imread(referencia)
    if ref is None:
        raise FileNotFoundError(f"Não consegui abrir a referência: {referencia}")

    tela, monitor, fator = capturar(monitor_idx)
    res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
    _, sim, _, canto = cv2.minMaxLoc(res)

    if sim < limiar:
        return None
    altura, largura = ref.shape[:2]
    x, y = _centro(monitor, fator, canto, largura, altura)
    return x, y, float(sim)


# Cenário 4: espera com limite de tempo --------------------------------------
def esperar_e_localizar(referencia, limiar=0.85, timeout=10, intervalo=0.5,
                        parar=None, funcao=localizar):
    """Repete a busca até achar, estourar o timeout ou `parar` ser acionado."""
    inicio = time.monotonic()
    while time.monotonic() - inicio < timeout:
        if parar is not None and parar.is_set():
            return None
        achou = funcao(referencia, limiar)
        if achou is not None:
            return achou
        time.sleep(intervalo)
    return None


# Cenário 5: multiescala ------------------------------------------------------
def localizar_multiescala(referencia, limiar=0.80, monitor_idx=1,
                          escalas=(0.8, 1.0, 1.2, 1.4)):
    """Como `localizar`, mas testa a referência em vários tamanhos."""
    ref = cv2.imread(referencia)
    if ref is None:
        raise FileNotFoundError(f"Não consegui abrir a referência: {referencia}")

    tela, monitor, fator = capturar(monitor_idx)
    melhor = None   # (sim, canto, largura, altura)

    for escala in escalas:
        r = cv2.resize(ref, None, fx=escala, fy=escala)
        altura, largura = r.shape[:2]
        if altura < 8 or largura < 8:
            continue
        if altura > tela.shape[0] or largura > tela.shape[1]:
            continue
        res = cv2.matchTemplate(tela, r, cv2.TM_CCOEFF_NORMED)
        _, sim, _, canto = cv2.minMaxLoc(res)
        if melhor is None or sim > melhor[0]:
            melhor = (sim, canto, largura, altura)      # guarda a escala mais parecida

    if melhor is None or melhor[0] < limiar:
        return None
    sim, canto, largura, altura = melhor
    x, y = _centro(monitor, fator, canto, largura, altura)
    return x, y, float(sim)


# Cenário 6: detecção por cor -------------------------------------------------
def localizar_por_cor(hsv_min, hsv_max, area_minima=500, monitor_idx=1):
    """Acha a maior região dentro da faixa de cor HSV. Devolve (x, y, área) ou None."""
    tela, monitor, fator = capturar(monitor_idx)
    hsv = cv2.cvtColor(tela, cv2.COLOR_BGR2HSV)
    mascara = cv2.inRange(hsv, np.array(hsv_min), np.array(hsv_max))
    contornos, _ = cv2.findContours(mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contornos:
        return None

    maior = max(contornos, key=cv2.contourArea)
    area = cv2.contourArea(maior)
    if area < area_minima:
        return None

    x, y, largura, altura = cv2.boundingRect(maior)
    cx, cy = _centro(monitor, fator, (x, y), largura, altura)
    return cx, cy, float(area)
