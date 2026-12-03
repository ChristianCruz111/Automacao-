import time
from pynput.mouse import Controller, Button
from visao import localizar, esperar_e_localizar

mouse = Controller()

print("Feche o editor. Começando em 3 segundos...")
time.sleep(3)

# Tentativa 1: busca imediata
print("Busca imediata:", localizar("referencia.png"))

# Tentativa 2: espera até 10 s (abra o editor agora!)
print("Esperando o alvo aparecer por até 10 segundos...")
achou = esperar_e_localizar("referencia.png", limiar=0.85, timeout=10)

if achou is None:
    print("O alvo não apareceu dentro do tempo limite.")
else:
    x, y, sim = achou
    print(f"Achei em ({x}, {y}) com similaridade {sim:.2f}")
    mouse.position = (x, y)
    time.sleep(0.5)
    mouse.click(Button.left, 1)
