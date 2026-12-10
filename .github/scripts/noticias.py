import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

TEMAS = {
    "SAT contribuyentes México": "Fiscal",
    "reforma fiscal México": "Fiscal",
    "Resolución Miscelánea Fiscal": "Fiscal",
    "Suprema Corte contribuyentes": "Legal",
    "reforma ley DOF publica": "Legal",
    "Tribunal Federal de Justicia Administrativa": "Legal",
    "Secretaría de Hacienda": "Gobierno",
    "Secretaría de Economía México": "Gobierno",
    "El País SAT": "Fiscal",
    "SCJN comunicados": "Legal",
    "Gobierno de Nuevo León": "Gobierno",
}
POR_GRUPO = 4
OFICIALES_POR_GRUPO = 2
OFICIALES = {"El País SAT", "SCJN comunicados", "Gobierno de Nuevo León"}
MX = timezone(timedelta(hours=-6))
PREFERIDAS = r"finanzas|tesorer|econom|fiscal|impuesto|tr[aá]mite|empleo|inversi|desarrollo urbano|movilidad|trabajo|empresa|licencia|permiso|predial|catastro"
MAX_NOTAS = 12
DIAS = 14
SALIDA = sys.argv[1] if len(sys.argv) > 1 else "vista-previa/noticias/noticias.json"
AGENTE = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def leer(url, limite=None):
    req = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept-Language": "es-MX,es;q=0.9"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read(limite) if limite else r.read()


def local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def hijo(item, nombre):
    for e in item:
        if local(e.tag) == nombre:
            return e
    return None


def texto(item, nombre):
    e = hijo(item, nombre)
    return (e.text or "").strip() if e is not None else ""


def enlace_real(url):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    return q["url"][0] if "bing.com" in url and "url" in q else url


def imagen_rss(item):
    for e in item:
        nombre = local(e.tag)
        if nombre == "image" and (e.text or "").startswith("http"):
            return e.text.strip()
        if nombre in ("content", "thumbnail", "enclosure") and e.get("url", "").startswith("http"):
            if nombre != "enclosure" or e.get("type", "image").startswith("image"):
                return e.get("url")
    return ""


def ajustar(img):
    if img.startswith("http://"):
        img = "https://" + img[7:]
    if "bing.com/th" in img:
        img = re.sub(r"&(w|h|c)=\d+", "", img) + "&w=640&h=360&c=7"
    return img


def imagen_msn(url):
    m = re.search(r"/ar-(AA\w+)", url)
    if not m:
        return ""
    try:
        datos = json.loads(leer(f"https://assets.msn.com/content/view/v2/Detail/es-mx/{m.group(1)}"))
    except Exception:
        return ""
    portada = (datos.get("thumbnail") or {}).get("image") or {}
    fotos = [portada] + (datos.get("imageResources") or [])
    for f in fotos:
        if isinstance(f, dict) and str(f.get("url", "")).startswith("http"):
            return f["url"]
    return ""


def imagen_og(url):
    if "news.google.com" in url:
        return ""
    if "msn.com" in url:
        return imagen_msn(url)
    try:
        pagina = leer(url, 400_000).decode("utf-8", "ignore")
    except Exception:
        return ""
    for patron in (
        r'<meta[^>]+property=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image["\']',
        r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)',
    ):
        m = re.search(patron, pagina, re.I)
        if m:
            img = html.unescape(m.group(1)).strip()
            return urllib.parse.urljoin(url, img) if img else ""
    return ""


def ancho(url):
    try:
        d = leer(url, 65536)
    except Exception:
        return None
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(d[16:20], "big")
    if d[:6] in (b"GIF87a", b"GIF89a"):
        return int.from_bytes(d[6:8], "little")
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        if d[12:16] == b"VP8 ":
            return int.from_bytes(d[26:28], "little") & 0x3FFF
        if d[12:16] == b"VP8L":
            return (int.from_bytes(d[21:23], "little") & 0x3FFF) + 1
        if d[12:16] == b"VP8X":
            return int.from_bytes(d[24:27], "little") + 1
    if d[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(d):
            if d[i] != 0xFF:
                i += 1
                continue
            marca = d[i + 1]
            if marca in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(d[i + 7:i + 9], "big")
            if marca in (0xD8, 0x01) or 0xD0 <= marca <= 0xD7:
                i += 2
                continue
            i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    return None


def util(img):
    if not img or "placeholder" in img.lower():
        return ""
    if "bing.com/th" in img:
        a = ancho(re.sub(r"&(w|h|c)=\d+", "", img))
        if a is not None and a < 400:
            return ""
    return img


def fuente_de(url):
    host = urllib.parse.urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def notas_de(xml, origen):
    raiz = ET.fromstring(xml)
    for item in raiz.iter():
        if local(item.tag) != "item":
            continue
        titulo = html.unescape(texto(item, "title"))
        enlace = enlace_real(texto(item, "link"))
        fuente = texto(item, "source")
        if origen == "google" and fuente and titulo.endswith(" - " + fuente):
            titulo = titulo[: -len(" - " + fuente)].strip()
        if not fuente:
            fuente = fuente_de(enlace)
        try:
            fecha = parsedate_to_datetime(texto(item, "pubdate"))
        except Exception:
            continue
        if fecha.tzinfo is None:
            fecha = fecha.replace(tzinfo=timezone.utc)
        if titulo and enlace:
            yield {"titulo": titulo, "fuente": fuente, "enlace": enlace, "fecha": fecha, "imagen": imagen_rss(item)}


def anteriores():
    try:
        with open(SALIDA, encoding="utf-8") as f:
            return {n["enlace"]: datetime.fromisoformat(n["fecha"]) for n in json.load(f).get("notas", [])}
    except Exception:
        return {}


def scjn():
    pagina = leer("https://www.scjn.gob.mx/multimedia/comunicados").decode("utf-8", "replace")
    previas, ahora = anteriores(), datetime.now(timezone.utc)
    filas = re.findall(r'comunicado\.asp\?id=(\d+)"[^>]*>([^<]+)</a>', pagina)
    for i, (num, titulo) in enumerate(filas[:6]):
        enlace = f"https://www.internet2.scjn.gob.mx/red2/comunicados/comunicado.asp?id={num}"
        fecha = previas.get(enlace) or (ahora - timedelta(minutes=i) if i < 3 else None)
        if fecha:
            yield {"titulo": html.unescape(titulo.strip()), "fuente": "SCJN", "enlace": enlace, "fecha": fecha, "imagen": ""}


def nuevo_leon():
    base = "https://www.nl.gob.mx"
    pagina = leer(base + "/es/noticias").decode("utf-8", "replace")
    patron = r'<img src="([^"]+)"[^>]*>.*?Publicado el (\d\d)/(\d\d)/(\d{4}).*?href="(/es/boletines/[^"]+)".*?field--type-string[^>]*>([^<]+)<'
    for img, d, m, a, ruta, titulo in re.findall(patron, pagina, re.S):
        yield {
            "titulo": html.unescape(titulo.strip()),
            "fuente": "Gobierno de Nuevo León",
            "enlace": base + ruta,
            "fecha": datetime(int(a), int(m), int(d), 12, tzinfo=MX),
            "imagen": urllib.parse.urljoin(base, img),
            "prioridad": 1 if re.search(PREFERIDAS, urllib.parse.unquote(img) + " " + titulo, re.I) else 0,
        }


def el_pais():
    for n in notas_de(leer("https://feeds.elpais.com/mrss-s/list/ep/site/elpais.com/tag/sat_a"), "feed"):
        n["fuente"] = "EL PAÍS"
        yield n


DIRECTAS = {"El País SAT": el_pais, "SCJN comunicados": scjn, "Gobierno de Nuevo León": nuevo_leon}


def buscar(tema):
    if tema in DIRECTAS:
        try:
            notas = list(DIRECTAS[tema]())
        except Exception as e:
            print(f"{tema} sin respuesta: {e}")
            return []
        print(f"directa: {len(notas)} notas para {tema}")
        return notas
    q = urllib.parse.quote(tema)
    fuentes = [
        ("bing", f"https://www.bing.com/news/search?q={q}&format=rss&setlang=es-MX&cc=MX"),
        ("google", f"https://news.google.com/rss/search?q={urllib.parse.quote(f'{tema} when:{DIAS}d')}&hl=es-419&gl=MX&ceid=MX:es-419"),
    ]
    for origen, url in fuentes:
        try:
            notas = list(notas_de(leer(url), origen))
        except Exception as e:
            print(f"{origen} sin respuesta para {tema}: {e}")
            continue
        if notas:
            print(f"{origen}: {len(notas)} notas para {tema}")
            return notas
    return []


def main():
    limite = datetime.now(timezone.utc) - timedelta(days=DIAS)
    vistas, notas = set(), []
    for tema in TEMAS:
        for n in buscar(tema):
            clave = re.sub(r"\W+", " ", n["titulo"].lower()).strip()
            if n["fecha"] < limite or clave in vistas or len(n["titulo"]) < 30:
                continue
            vistas.add(clave)
            n["tema"] = tema
            notas.append(n)
    if not notas:
        print("No se obtuvieron notas; se conserva el archivo anterior.")
        return
    notas.sort(key=lambda n: n["fecha"], reverse=True)
    cuenta, elegidas = {}, []
    for n in sorted(notas, key=lambda n: -n.get("prioridad", 0)):
        g = TEMAS[n["tema"]]
        if n["tema"] in OFICIALES and cuenta.get(g, 0) < OFICIALES_POR_GRUPO:
            cuenta[g] = cuenta.get(g, 0) + 1
            elegidas.append(n)
    for n in notas:
        if n in elegidas:
            continue
        g = TEMAS[n["tema"]]
        if cuenta.get(g, 0) < POR_GRUPO:
            cuenta[g] = cuenta.get(g, 0) + 1
            elegidas.append(n)
    for n in notas:
        if len(elegidas) >= MAX_NOTAS:
            break
        if n not in elegidas:
            elegidas.append(n)
    notas = sorted(elegidas[:MAX_NOTAS], key=lambda n: n["fecha"], reverse=True)
    for n in notas:
        if n["tema"] in DIRECTAS and n["imagen"]:
            n["imagen"] = util(n["imagen"])
            continue
        n["imagen"] = util(imagen_og(n["enlace"])) or util(n["imagen"])
        n["imagen"] = ajustar(n["imagen"]) if n["imagen"] else ""
    print(f"{sum(1 for n in notas if n['imagen'])} de {len(notas)} notas con foto del medio.")
    salida = {
        "actualizado": datetime.now(timezone.utc).isoformat(timespec="minutes"),
        "notas": [{k: v for k, v in dict(n, fecha=n["fecha"].isoformat(timespec="minutes")).items() if k != "prioridad"} for n in notas],
    }
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(notas)} notas guardadas.")


if __name__ == "__main__":
    main()
