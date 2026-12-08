import urllib.request, re, sys
A = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": A, "Accept-Language": "es-MX"}), timeout=25)
    return r.read(900000).decode("utf-8", "replace")
b = get("https://www.scjn.gob.mx/multimedia/comunicados")
i = b.find("comunicado.asp?id=")
print("SCJN BLOQUE:", re.sub(r"\s+", " ", b[i-1500:i+1500]))
c = get("https://www.internet2.scjn.gob.mx/red2/comunicados/comunicado.asp?id=8595")
print("SCJN NOTA:", re.findall(r'<meta[^>]+>', c)[:12], re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",c))[:900])
print("SCJN IMGS:", re.findall(r'<img[^>]+src="([^"]+)"', c)[:6])
n = get("https://www.nl.gob.mx/es/noticias")
print("NL HREFS:", re.findall(r'href="([^"]+)"', n))
i = n.find("views-row")
print("NL BLOQUE:", re.sub(r"\s+", " ", n[i:i+2500]))
