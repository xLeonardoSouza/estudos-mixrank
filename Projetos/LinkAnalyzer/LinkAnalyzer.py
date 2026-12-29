urls = [
    "https://exemplo.com/foto1.jpg",
    "https://exemplo.com/pagina",
    "https://site.org/imagens/gato.png",
    "https://site.org/sobre",
    "https://outro.net/logo.png",
]

# Va
# Funções de Checagem

def eh_imagem(url):
    return url.strip().lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp"))

assert eh_imagem("https://exemplo.com/foto1.jpg")
assert not eh_imagem("https://site.org/sobre")

def dominio(url):
    return url.split("/")[2]

assert dominio("https://site.org/sobre") == "site.org"

def dominios_unicos(urls):
    resultado = set()
    for x in urls:
        site = dominio(x)
        resultado.add(site)
    return resultado

assert dominios_unicos(urls) == {"exemplo.com", "site.org", "outro.net"}

def contar_dominios(urls):
    selecao = {}
    for x in urls:
        site = dominio(x)
        selecao[site] = selecao.get(site, 0) + 1
    return selecao

assert contar_dominios(urls) == {"exemplo.com": 2, "site.org": 2, "outro.net": 1}

def imagens_por_dominio(urls):
    selecao = {}
    for x in urls:
        site = dominio(x)
        if eh_imagem(x):
            selecao[site] = selecao.get(site, 0) + 1
    return selecao

assert imagens_por_dominio(urls) == {"exemplo.com": 1, "site.org": 1, "outro.net": 1}

