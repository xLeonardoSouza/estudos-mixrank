# Funções estabelecidas

def palindromo(palavra):
    return palavra.strip().upper()[::-1] == palavra.strip().upper()

def contar_vogais(texto):
    num_vogais = 0
    for x in texto:
       if x.lower() in "aeiou":
           num_vogais += 1
    return num_vogais

def min_e_max(lista):
    menor = lista[0]
    maior = lista[0]
    for x in lista:
        if x >= maior:
            maior = x
        if x <= menor:
            menor = x
    return (menor, maior)

def val_unicos(lista):
    return len(set(lista))

#Testes das funções

assert palindromo("Ovo")
assert palindromo("Arara")
assert not palindromo("Python")
assert contar_vogais("Banana") == 3
assert contar_vogais("AEIOU") == 5
assert contar_vogais("Brks") == 0
assert min_e_max([1, 2, 3, 4, 5]) == (1, 5)
assert min_e_max([4, 8, 15, 16, 23, 42]) == (4, 42)
assert val_unicos([1, 1, 4, 5, 6, 7, 7, 8]) == 6
assert val_unicos([1, 2, 2, 3, 3, 3]) == 3