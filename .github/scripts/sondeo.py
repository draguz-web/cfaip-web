import urllib.request, re
A = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": A, "Accept-Language": "es-MX"}), timeout=25)
    return r.read(900000).decode("utf-8", "replace")
n = get("https://www.nl.gob.mx/es/noticias")
i = n.find('/es/boletines/')
print("NL LISTA:", re.sub(r"\s+", " ", n[i-800:i+1400]))
u = "https://www.nl.gob.mx" + re.search(r'href="(/es/boletines/[^"]+)"', n).group(1)
c = get(u)
print("NL NOTA meta:", [m for m in re.findall(r'<meta[^>]+>', c) if re.search(r'og:|date|time', m)])
print("NL NOTA time:", re.findall(r'<time[^>]*>[^<]*</time>', c)[:3], re.findall(r'\d{1,2} de [a-z]+ de 20\d\d', c)[:3])
