import numpy as np

# definindo lista
a = [1,2,3,4,5]

# em um array numpy todos os valores sao do mesmo tipo
b = np.array(a)
c = b * 2
print(c)

# array bidimensional
d = np.array([[1,2,3,],[4,5,6]])
print(d)
print(d[0,0])

# imprimindo a classe
print(type(d))  

# imprimindo o tipo de dado
print(d.dtype)

# convertendo entre tipos de dados
# d é do tipo int64, vamos converter pra int8
d_uint8 = d.astype(np.uint8)
print(d_uint8.dtype)

# verificar o que ocorre com os intervalos
e = np.array([-10, -1, 0, 100, 255, 256, 257, 300, 500])
e_uint8 = e.astype(np.uint8)

# no lugar de 300 e 500 temos o resto da divisão inteira
# 300%256 e 500%256. Os valores -10, -1 e 256 são convertidos como volta
# volta 10, volta 1 etc -> 256 -10= 246 ...

e_uint8 = np.clip(e, 0, 255).astype(np.uint8)
print(e_uint8)


# alterando manualmente
e = np.array([-10, -1, 0, 100, 255, 256, 257, 300, 500])
e = e + abs(e.min())
print(e)

escala = 255/ e.max()
e = e * escala
print(e.dtype)
print(e)

# verificando os intervalos usando o numpy
print(np.iinfo(np.int32))

# criando uma copia
d2 = np.array([[1,2,3], [4,5,6]])
print(d2.dtype)

# criando uma matriz de zeros
m = np.zeros((2,2),dtype=float)
print(m)

# tambem podemos criar uma matriz preenchida com um determinado valor
m = np.full((2,2), 6)
print(m)

# matriz identidade
m = np.eye(3)
print(m)

# usando indices
m = np.array([[1,2,3,4], [5,6,7,8], [9,10,11,12]])
print(m)
print(m[:, 0:2])

# alterando valores
m[:,0] = 100
print(m)

# somando valores
a = np.array([[1,2], [3,4]])
b = np.array([[5,6], [7,8]])
print(a + b)

# multiplicação
print(a * b)

# divisao
print(b / a)

# matriz transposta
print(a.T)

# potenciacao
print(a**2)
print(np.power(a,2))

# radiciacao
print(np.sqrt(a))

# funcoes trigonometricas
tetha = np.deg2rad(45)
print(np.sin(tetha))
print(np.cos(tetha))

# %% loops e condicoes
lista = [1,2,3,10,11,12]

for itens in lista:
    if itens > 10:
        print(itens)
        
# funcoes

def testa_lista(lista, valor):
    for i in lista:
        if i > valor:
            print(i)
            
testa_lista(lista,1)

def mult_matriz(a,b):
    c = a * b
    return c

mult_matriz(a,b)