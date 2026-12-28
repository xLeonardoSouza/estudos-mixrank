def paridade(num):
    if num % 2 == 0:
        return True
    else:
        return False

def media(lista):
    total_media = 0
    for n in lista:
        total_media += n
    return total_media / len(lista)

# Exercício B
numeros = [4, 8, 15, 16, 23, 42]
total = 0

for n in numeros:
    total += n
assert total == 108

maior = numeros[0]
for n in numeros:
    if n > maior:
        maior = n
assert maior == 42

qnt_pares = 0
for n in numeros:
    if paridade(n):
        qnt_pares += 1
assert qnt_pares == 4

# Exercício C

assert media([2, 4, 6]) == 4
assert media([19]) == 19