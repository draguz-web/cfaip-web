import urllib.request, re
A = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": A, "Accept-Language": "es-MX"}), timeout=25)
    return r.read(900000).decode("utf-8", "replace")
for u in ["https://www.internet2.scjn.gob.mx/red2/comunicados/comunicado.asp?id=8595", "http://www.internet2.scjn.gob.mx/red2/comunicados/comunicado.asp?id=8595"]:
    try:
        c = get(u); print("SCJN NOTA OK", u, re.findall(r'<img[^>]+src="([^"]+)"', c)[:5], re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",c))[:600])
    except Exception as e:
        print("SCJN NOTA ERR", u, e)
n = get("https://www.nl.gob.mx/es/noticias")
print("NL HREFS:", re.findall(r'href="([^"]+)"', n))
i = n.find("<main")
print("NL MAIN:", re.sub(r"\s+", " ", n[i:i+4000]))
