import cv2
from matplotlib import pyplot as plt

img = cv2.imread("cachorro.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
b, g, r = cv2.split(img)

canais = {'Azul': b, 'Verde': g, 'Vermelho': r}
medias = {cor: canal.mean() for cor, canal in canais.items()}
mais_claro = max(medias, key=medias.get)
mais_escuro = min(medias, key=medias.get)

print(f"Canal mais claro: {mais_claro}")
print(f"Canal mais escuro: {mais_escuro}")

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
plt.imshow(img_rgb)
plt.title("Imagem Original")
plt.axis('off')

plt.subplot(1, 2, 2)
cores = ('b', 'g', 'r')
labels = ('Canal Azul', 'Canal Verde', 'Canal Vermelho')
for i, col in enumerate(cores):   
    hist = cv2.calcHist([img], [i], None, [256], [0, 256])
    plt.plot(hist, color=col, label=labels[i])
    
plt.title("Comparação de Canais (B, G, R)")
plt.xlabel("Intensidade")
plt.ylabel("Qtd de Pixels")
plt.legend()

plt.show()