
# teste = [
#     {"name": "Henrique",
#      "age": 19,
#      "alo": "alo"}
#     ]

# teste[0]["name"] = "João"

# print(teste[0]["name"])


# preco = [100,50,75,25]
# dolar = 5.25

# cambio = list(map(lambda x: x * dolar, preco));
# print(cambio)

# filtar = list(filter(lambda x: x % 2 == 0, preco));
# print(filtar)


# convidados = ["Henrique", "Luiz", "Pedro", "José"]
# confirmados = ["Henrique", "Pedro"]

# nao_confirmados = [convidado for convidado in convidados if convidado not in confirmados];
# print(nao_confirmados)

# meuConjunto = set()
# meuConjunto.add(10)
# meuConjunto.add(20);
# print(meuConjunto)


import numpy as np
import matplotlib.pyplot as plt

# Dados

x = [1, 2, 3, 4, 5]

y = [2, 4, 1, 3, 0]

 

# Criar um gráfico de linha

plt.bar(x, y)

 

# Adicionar rótulos aos eixos

plt.xlabel('Eixo X')

plt.ylabel('Eixo Y')

 

# Adicionar um título ao gráfico

plt.title('Exemplo de Gráfico de Linha')

 

# Mostrar o gráfico

plt.show()