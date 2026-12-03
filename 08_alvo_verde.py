import cv2
import numpy as np

textos = ["Enviar", "Enviando", "Concluido"]   # sem acento: a fonte do OpenCV não desenha acentos

print("Clique na janela e aperte qualquer tecla para fechar.")
i = 0
while True:
    quadro = np.full((300, 500, 3), 255, dtype=np.uint8)            # fundo branco
    cv2.rectangle(quadro, (150, 80), (350, 220), (0, 200, 0), -1)   # botão verde (BGR)
    cv2.putText(quadro, textos[i % len(textos)], (175, 165),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
    cv2.imshow("Botao verde (mova a janela)", quadro)
    if cv2.waitKey(1500) != -1:
        break
    i += 1

cv2.destroyAllWindows()
