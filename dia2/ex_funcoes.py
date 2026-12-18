# Exercício A: crie uma função que devolve uma saudação personalizada.

def saudacao(nome):
    return f"Olá, {nome}!"

nome = input("Digite seu nome: ")
print(saudacao(nome))

# exercício D: crie uma função que devolve o triplo de um número e outra função que imprime o triplo de um número.
def triplo(numero):
    return numero * 3

def mostra_triplo(numero):
    print(f"O triplo de {numero} é {triplo(numero)}")

num = int(input("Digite um número: "))

a = triplo(num)
b = mostra_triplo(num)

print(a)
