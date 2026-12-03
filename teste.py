from visao import capturar

imagem, monitor, fator = capturar()
print("Monitor:", monitor)
print("Tamanho da captura (altura, largura, canais):", imagem.shape)
print("Fator de escala:", round(fator, 2))
