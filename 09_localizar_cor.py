import time
from pynput.mouse import Controller
from visao import localizar_por_cor

mouse = Controller()
time.sleep(3)

# Faixa HSV do verde: matiz 40-85, saturação e brilho acima de 80
achou = localizar_por_cor((40, 80, 80), (85, 255, 255), area_minima=500)

if achou is None:
    print("Não achei nenhuma região verde grande o bastante.")
else:
    x, y, area = achou
    print(f"Região verde em ({x}, {y}), área {area:.0f} px²")
    mouse.position = (x, y)
