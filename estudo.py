# Lista de números de 1 a 10
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Lista com quatro nomes
nomes = ["Eduardo", "João", "Maria", "Ana"]

# Lista com ano de nascimento e ano atual
anos = [2000, 2026]

#Percorrer uma lista com for
frutas = ["Maçã", "Banana", "Laranja", "Uva"]

for fruta in frutas:
    print(fruta)

#Soma dos números ímpares de 1 a 10
soma = 0

for numero in range(1, 11):
    if numero % 2 != 0:
        soma += numero

print("Soma dos ímpares:", soma)

#Números de 1 a 10 em ordem decrescente
for numero in range(10, 0, -1):
    print(numero)


#Tabuada de um número
numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

#Soma de uma lista usando try-except
numeros = [10, 20, 30, 40, 50]
try:
    soma = 0

    for numero in numeros:
        soma += numero

    print("Soma:", soma)

except Exception as erro:
    print("Ocorreu um erro:", erro)

#Média dos valores com tratamento de divisão por zero
numeros = [10, 20, 30, 40, 50]

try:
    soma = 0

    for numero in numeros:
        soma += numero

    media = soma / len(numeros)

    print("Média:", media)

except ZeroDivisionError:
    print("Não é possível calcular a média de uma lista vazia.")

