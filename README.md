# Visão Computacional (VCOM)

Repositório com scripts e imagens da disciplina de **Visão Computacional (VCOM)** em **Python**, abordando fundamentos de manipulação numérica com **NumPy**, leitura e análise de imagens com **scikit-image** e **OpenCV**, além de correção de vinheta (*vignetting*) e ajuste de contraste.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Arrays-013243?logo=numpy&logoColor=white)
![scikit-image](https://img.shields.io/badge/scikit--image-Image_Processing-EE4C2C)
![OpenCV](https://img.shields.io/badge/OpenCV-cv2-5C3EE8?logo=opencv&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualiza%C3%A7%C3%A3o-11557C)

## Estrutura do Repositório

| Arquivo | Descrição |
| :--- | :--- |
| `base_numpy.py` | Introdução ao **NumPy**: criação de arrays uni e bidimensionais, conversão de tipos (`int64` para `uint8`), comportamento de intervalos/overflow, escalonamento e multiplicação de matrizes. |
| `utilizacao_de_imagens.py` | Leitura e inspeção de imagens como arrays NumPy (`type`, `dtype`, `shape`, mínimo, máximo e média), visualização com **Matplotlib**, cálculo de histograma e função de distribuição acumulada (`cdf`) com **scikit-image** e **OpenCV**. |
| `vignetting.py` | Correção de efeito de vinheta (*vignetting*) em imagem de 16 bits (`IMG_0080_5.tif`) com parâmetros de sensor/lente (`blackLevel`, coeficientes radiais `k0..k5`), conversão de luminância e ajuste de contraste. |
| `IMG_0080_5.tif` | Imagem TIFF original utilizada no script `vignetting.py`. |
| `imagem_contraste.tif` | Imagem TIFF resultante/relacionada ao processamento de contraste. |

## Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Computação Numérica:** NumPy
- **Processamento de Imagens:** scikit-image (`skimage`), OpenCV (`cv2`)
- **Visualização:** Matplotlib

## Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/martellileo/VCOM.git
   cd VCOM
   ```
2. Instale as dependências necessárias:
   ```bash
   pip install numpy matplotlib scikit-image opencv-python
   ```
3. Execute o script desejado dentro da pasta do repositório (para que os caminhos relativos das imagens `.tif` funcionem):
   ```bash
   python base_numpy.py
   python utilizacao_de_imagens.py
   python vignetting.py
   ```
