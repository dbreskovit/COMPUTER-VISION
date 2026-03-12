import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread("baixo_contraste.jpg", 0)
img_eq = cv2.equalizeHist(img)

def get_cdf(imagem):  
    hist, bins = np.histogram(imagem.flatten(), 256, [0, 256])
    cdf = hist.cumsum()
    cdf_normalized = cdf * hist.max() / cdf.max()
    return cdf_normalized

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0, 0].imshow(img, cmap='gray')
axes[0, 0].set_title("Original (Baixo Contraste)")
axes[0, 1].imshow(img_eq, cmap='gray')
axes[0, 1].set_title("Equalizada (Contraste Melhorado)")

for i, (imagem, titulo) in enumerate(zip([img, img_eq], ["Original", "Equalizada"])):
    axes[1, i].hist(imagem.ravel(), 256, [0, 256], color='gray', alpha=0.5)
    ax_cdf = axes[1, i].twinx() 
    ax_cdf.plot(get_cdf(imagem), color='red', linewidth=2)
    axes[1, i].set_title(f"Histograma e CDF - {titulo}")

plt.tight_layout()
plt.show()