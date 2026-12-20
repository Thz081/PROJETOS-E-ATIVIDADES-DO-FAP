from html.parser import HTMLParser
from pathlib import Path


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.arquivos = set()
        self.campos = set()
        self.rotulos = set()

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if tag == "link" and atributos.get("rel") == "stylesheet":
            self.arquivos.add(atributos["href"])
        if tag == "script":
            self.arquivos.add(atributos["src"])
        if tag == "input":
            self.campos.add(atributos["id"])
        if tag == "label":
            self.rotulos.add(atributos["for"])


pasta = Path(__file__).parent / "LOGIN LANDING PAGE"
pagina = Pagina()
pagina.feed((pasta / "login.html").read_text(encoding="utf8"))
pagina.close()
assert pagina.campos == pagina.rotulos == {"apelido", "codigo"}
assert pagina.arquivos == {"login.css", "login.js"}
for arquivo in pagina.arquivos:
    assert (pasta / arquivo).read_text(encoding="utf8").strip(), arquivo
