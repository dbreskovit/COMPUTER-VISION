import cv2
from matplotlib import pyplot as plt

img_sub = cv2.imread("escura.jpg", 0)    
img_super = cv2.imread("clara.jpg", 0)   
img_baixo = cv2.imread("cinza.jpg", 0)   

imagens = [img_sub, img_super, img_baixo]
titulos = ["Subexposta", "Superexposta", "Baixo Contraste"]

fig, axes = plt.subplots(2, 3, figsize=(15, 8))

for i in range(3):   
    axes[0, i].imshow(imagens[i], cmap='gray')
    axes[0, i].set_title(titulos[i])
    axes[0, i].axis('off')
    axes[1, i].hist(imagens[i].ravel(), 256, [0, 256], color='black')
    axes[1, i].set_title(f"Histograma: {titulos[i]}")

plt.tight_layout()
plt.show()