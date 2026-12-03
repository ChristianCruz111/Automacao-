import time
import cv2
from visao import localizar, localizar_multiescala

ref = cv2.imread("referencia.png")
antiga = cv2.resize(ref, None, fx=1 / 1.2, fy=1 / 1.2)
cv2.imwrite("referencia_antiga.png", antiga)
print("Criei referencia_antiga.png: o alvo 'cresceu' 20% desde que foi recortado.")

print("Deixe o alvo visível. Começando em 3 segundos...")
time.sleep(3)

inicio = time.time()
print("Escala única :", localizar("referencia_antiga.png", limiar=0.85))
print(f"   tempo: {time.time() - inicio:.2f} s")

inicio = time.time()
print("Multiescala  :", localizar_multiescala("referencia_antiga.png", limiar=0.80))
print(f"   tempo: {time.time() - inicio:.2f} s")
