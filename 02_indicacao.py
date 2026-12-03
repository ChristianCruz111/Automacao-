import time
from pynput.mouse import Controller
from visao import posicao_por_indicacao

mouse = Controller()

print("Leve o mouse até o alvo e aperte F8.")
posicao = posicao_por_indicacao()
print("Posição registrada:", posicao)


mouse.move(300, 200)
time.sleep(1)
mouse.position = posicao
print("De volta ao alvo indicado.")
