import time
from pynput.keyboard import Controller, Key
from pynput.mouse import Button
from pynput.mouse import Controller as Mouse
from visao import posicao_por_indicacao

CLICAR = True   # mude para False e veja onde o texto cai

teclado = Controller()
mouse = Mouse()

print("Leve o mouse até a área de texto do editor e aperte F8.")
posicao = posicao_por_indicacao()

print("Você pode trocar de janela. Começando em 5 segundos...")
time.sleep(5)

if CLICAR:
    mouse.position = posicao
    time.sleep(0.3)
    mouse.click(Button.left, 1)
    time.sleep(0.5)          # pausa curta: dá tempo de o foco mudar

teclado.type("Relatório digitado por Python")
teclado.tap(Key.enter)

for item in ["Arroz", "Feijão", "Café", "Leite"]:
    teclado.type(item)
    teclado.tap(Key.enter)
    time.sleep(0.2)
