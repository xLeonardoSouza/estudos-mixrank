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

def mais_frequente(dicionario):
    most_freq_key = None
    most_freq_value = None
    for x, y in dicionario.items():
        if most_freq_value is None or y > most_freq_value:
            most_freq_key = x
            most_freq_value = y
    return most_freq_key

assert mais_frequente({"a": 2, "b": 5, "c": 1}) == "b"
assert mais_frequente(contar_palavras("O rato roeu o sapato do rei de roma")) == "o"
assert mais_frequente({}) is None
assert mais_frequente({1: 5, 2: 3}) == 1