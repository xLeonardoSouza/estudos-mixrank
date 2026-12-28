# Exercicio B - Quantas vezes a palavra aparece
def contar_palavras(frase):
    words = {}
    for x in frase.lower().split():
        words[x] = words.get(x, 0) + 1
    return words

assert contar_palavras("voce nao me pega voce nao me pega") == {"voce": 2, "nao": 2, "me": 2, "pega": 2}
assert contar_palavras("a casa e a rua") == {"a": 2, "casa": 1, "e": 1, "rua": 1}
assert contar_palavras("Oi oi OI") == {"oi": 3}
assert contar_palavras("") == {}

# Exercicio C - Chave com maior valor

def mais_frequente(dict):
    most_freq = ("a", 0)
    for x, y in dict.items():
        if y > most_freq[1]:
            most_freq = (f"{x}", y)
    return most_freq[0]

assert mais_frequente({"a": 2, "b": 5, "c": 1}) == "b"
assert mais_frequente(contar_palavras("O rato roeu o sapato do rei de roma")) == "o"