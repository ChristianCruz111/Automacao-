import time
import cv2
from visao import capturar

print("Deixe o alvo visível na tela. Capturando em 5 segundos...")
time.sleep(5)

tela, monitor, fator = capturar()

# Reduz a imagem só para caber na janela de seleção
escala = min(1.0, 1280 / tela.shape[1])
miniatura = cv2.resize(tela, None, fx=escala, fy=escala)

x, y, w, h = cv2.selectROI(
    "Selecione o alvo e aperte Enter", miniatura, showCrosshair=True
)
cv2.destroyAllWindows()

if w == 0 or h == 0:
    print("Nada foi selecionado.")
else:
    x, y, w, h = (int(v / escala) for v in (x, y, w, h))
    cv2.imwrite("referencia.png", tela[y:y + h, x:x + w])
    print(f"Referência salva em referencia.png ({w}x{h} px)")
