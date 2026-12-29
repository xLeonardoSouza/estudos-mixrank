from pathlib import Path
arq = Path(__file__).parent / "Urls_teste.txt" # o / está guardando já o diretório do futuro arquivo Urls_teste.txt pra que seja o mesmo que o do .py
arq.write_text("a.com\n\nb.com\n", encoding="utf-8") # estou escrevendo a url no arquivo, como ele não existe ele já está sendo criado

def ler_urls(caminho):
    urls = []
    with open(caminho, "r", encoding="utf-8") as file:
        for linha in file:
            url = linha.strip()
            if url:
                urls.append(url)
        return urls

assert ler_urls(arq) == ["a.com", "b.com"]

def ler_numero(texto):
    try:
        num = int(texto.strip())
    except ValueError:
        num = None
    return num

assert ler_numero("43") == 43
assert ler_numero("  7  ") == 7
assert ler_numero("abc") is None
assert ler_numero("") is None

def contar_linhas(caminho):
    contador = 0
    try:
        with open(caminho, "r", encoding="utf-8") as file:
            for linha in file:
                contador += 1
            return contador
    except FileNotFoundError:
        return contador

assert contar_linhas(arq) == 3
assert contar_linhas(Path(__file__).parent / "fantasma.txt") == 0