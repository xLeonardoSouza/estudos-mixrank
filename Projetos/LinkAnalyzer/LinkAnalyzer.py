urls = [
    "https://exemplo.com/foto1.jpg",
    "https://exemplo.com/pagina",
    "https://site.org/imagens/gato.png",
    "https://site.org/sobre",
    "https://outro.net/logo.png",
]

# Funções de Checagem

def eh_imagem(url):
    return url.strip().lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp"))

assert eh_imagem("https://exemplo.com/foto1.jpg")
assert not eh_imagem("https://site.org/sobre")

def dominio(url):
    return url.split("/")[2]

assert dominio("https://site.org/sobre") == "site.org"

def dominios_unicos(urls):
    dominios_unicos = set()
    for x in urls:
        dominios_unicos.add(x.split("/")[2])
    return set(dominios_unicos)

assert dominios_unicos(urls) == {"exemplo.com", "site.org", "outro.net"}
