import numpy as np
from matplotlib import pyplot as plt
from skimage.util import img_as_float, img_as_ubyte, img_as_uint
import skimage
from skimage.exposure import histogram
import os
from skimage import io, color

img_original = io.imread("IMG_0080_5.tif")

def imprimeInfo(img_original):
    print(f'Classe de dado: {type(img_original)}')
    print(f'Tipo de variável: {img_original.dtype}')
    print(f'Dimensão: {img_original.shape}')
    print(f'Mínimo, média e máximo: {img_original.min(), img_original.mean(), img_original.max()}')
    print(f'Desvio padrão: {img_original.std()}')
    print(f'Amplitude: {img_original.max()-img_original.min()}')

print("--- Informações da Imagem Original ---")
imprimeInfo(img_original)

# dados
bits = 16
iso = 800
gain = iso / 100
blackLevel = 4800
exposureTime = 1/34

a1 = 0.00036494025950395686
a2 = 8.8666518209275022e-08
a3 = 1.4911493946260918e-05

cx = 697.57412520205469
cy = 483.3379020042467

k0 = -0.00011488197737851787
k1 = 1.183167572859751e-06
k2 = -1.171867123703797e-08
k3 = 3.3530562168475598e-11
k4 = -4.1718260305381848e-14
k5 = 1.8823938615703626e-17

# variaveis
p = img_original.astype(np.float64) / (2**bits)
p_BL = blackLevel / (2**bits)

# modelo de vignetting
rows, cols = img_original.shape
y, x = np.indices((rows, cols))

# distancia radial
r = np.sqrt((x - cx)**2 + (y - cy)**2)

# polinomio k e fator V
k = 1 + k0*r + k1*(r**2) + k2*(r**3) + k3*(r**4) + k4*(r**5) + k5*(r**6)
V = 1 / k

# imagem corrigida
img_vignetting = img_original.astype(np.float64) * V

# radiancia
term2 = a1 / gain
term3 = (p - p_BL) / (exposureTime + a2*y - a3*exposureTime*y)
L = V * term2 * term3

# realce linear
Ymax = 255
Xmin = L.min()
Xmax = L.max()

L_contraste = Ymax * (L - Xmin) / (Xmax - Xmin)
L_contraste = L_contraste.astype(np.uint8)

print("\n--- Informações da Imagem de Radiância (8 bits) ---")
imprimeInfo(L_contraste)

io.imsave("imagem_contraste.tif", L_contraste, check_contrast=False)

# figure plots 
plt.figure(figsize=(18, 5))

plt.subplot(131)
plt.title('Imagem Original')
im_orig = plt.imshow(img_original, cmap='gray')
plt.colorbar(im_orig, fraction=0.046, pad=0.04)
plt.axis('on')

plt.subplot(132)
plt.title('Fator de Vignetting (V)')
im_v = plt.imshow(V, cmap='gray')
plt.colorbar(im_v, fraction=0.046, pad=0.04)
plt.axis('on')

plt.subplot(133)
plt.title('Radiância L (8 bits)')
im_L = plt.imshow(L_contraste, cmap='gray', vmin=0, vmax=255)
plt.colorbar(im_L, fraction=0.046, pad=0.04)
plt.axis('on')

plt.tight_layout()
plt.show()