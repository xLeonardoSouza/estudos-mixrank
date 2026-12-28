# Aula 2: funções

# Exercício A: saudação personalizada
def saudacao(nome):
    return f"Olá, {nome}!"

assert saudacao("Ana") == "Olá, Ana!"


# Exercício B: área do retângulo
def area_retangulo(base, altura):
    return base * altura

assert area_retangulo(3, 4) == 12


# Exercício C: paridade
def paridade(num):
    if num % 2 == 0:
        return True
    else:
        return False

assert paridade(10)
assert not paridade(7)


# Exercício D: triplo (uma função devolve, a outra imprime)
def triplo(numero):
    return numero * 3

def mostra_triplo(numero):
    print(f"O triplo de {numero} é {triplo(numero)}")

assert triplo(4) == 12


# Exercício E: Celsius para Fahrenheit
def celsius_p_f(c):
    return (c * 9 / 5) + 32

assert celsius_p_f(0) == 32
assert celsius_p_f(100) == 212


# Exercício F: o maior de dois números, sem max()
def maior(a, b):
    if a > b:
        return a
    else:
        return b

assert maior(3, 9) == 9
assert maior(10, 2) == 10
assert maior(5, 5) == 5


# Exercício G: soma de 0 até n
def somatoria_ate(n):
    total = 0
    for i in range(0, n + 1):
        total += i
    return total

assert somatoria_ate(5) == 15
assert somatoria_ate(10) == 55
assert somatoria_ate(0) == 0
assert somatoria_ate(1) == 1


# Exercício I: quantidade de pares de 1 até n
def qnt_pares_ate(n):
    qnt_pares = 0
    for i in range(1, n + 1):
        if paridade(i):
            qnt_pares += 1
    return qnt_pares

assert qnt_pares_ate(5) == 2
assert qnt_pares_ate(10) == 5
assert qnt_pares_ate(0) == 0
assert qnt_pares_ate(1) == 0

print("Todos os testes passaram com sucesso!")


# ---------- Partes interativas (as que pedem digitação) ----------

# Exercício A: usando a saudação
nome = input("Digite seu nome: ")
print(saudacao(nome))

# Exercício D: usando o triplo
num = int(input("Digite um número: "))
a = triplo(num)
b = mostra_triplo(num)
print(a)

# Exercício E: usando a conversão
celsius = float(input("Digite a temperatura em Celsius: "))
print(f"A temperatura em Fahrenheit é: {celsius_p_f(celsius)}")