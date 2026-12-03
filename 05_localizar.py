import cv2
from visao import capturar

ref = cv2.imread("referencia.png")
tela, monitor, fator = capturar()

res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
_, sim, _, canto = cv2.minMaxLoc(res)
print(f"Similaridade: {sim:.2f}")

altura, largura = ref.shape[:2]
fim = (canto[0] + largura, canto[1] + altura)
cv2.rectangle(tela, canto, fim, (0, 255, 0), 3)
cv2.imwrite("achado.png", tela)
print("Marcação salva em achado.png")

for limiar in (0.70, 0.80, 0.90, 0.95):
    print(f"Limiar {limiar:.2f}:", "achou" if sim >= limiar else "não achou")
