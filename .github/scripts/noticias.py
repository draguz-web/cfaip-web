import json
import os
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

TEMAS = [
    "SAT contribuyentes México",
    "reforma fiscal México",
    "créditos PyMEs México",
    "Bancomext financiamiento",
    "IMSS patrones",
    "Infonavit crédito",
]
MAX_NOTAS = 12
DIAS = 14
SALIDA = sys.argv[1] if len(sys.argv) > 1 else "vista-previa/noticias/noticias.json"


def leer(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (noticias)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def notas_de(xml):
    raiz = ET.fromstring(xml)
    for item in raiz.iter("item"):
        titulo = (item.findtext("title") or "").strip()
        fuente = (item.findtext("source") or "").strip()
        if fuente and titulo.endswith(" - " + fuente):
            titulo = titulo[: -len(" - " + fuente)].strip()
        enlace = (item.findtext("link") or "").strip()
        try:
            fecha = parsedate_to_datetime(item.findtext("pubDate"))
        except Exception:
            continue
        if titulo and enlace:
            yield {"titulo": titulo, "fuente": fuente, "enlace": enlace, "fecha": fecha}


def main():
    limite = datetime.now(timezone.utc) - timedelta(days=DIAS)
    vistas, notas = set(), []
    for tema in TEMAS:
        q = urllib.parse.quote(f"{tema} when:{DIAS}d")
        url = f"https://news.google.com/rss/search?q={q}&hl=es-419&gl=MX&ceid=MX:es-419"
        try:
            xml = leer(url)
        except Exception as e:
            print(f"Sin respuesta para {tema}: {e}")
            continue
        for n in notas_de(xml):
            clave = n["titulo"].lower()
            if n["fecha"] < limite or clave in vistas:
                continue
            vistas.add(clave)
            n["tema"] = tema
            notas.append(n)
    if not notas:
        print("No se obtuvieron notas; se conserva el archivo anterior.")
        return
    notas.sort(key=lambda n: n["fecha"], reverse=True)
    salida = {
        "actualizado": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "notas": [dict(n, fecha=n["fecha"].isoformat(timespec="minutes")) for n in notas[:MAX_NOTAS]],
    }
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(salida['notas'])} notas guardadas.")


if __name__ == "__main__":
    main()
