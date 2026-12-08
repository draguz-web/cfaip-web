import urllib.request, re
A = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for u in ["https://elpais.com/noticias/sat/", "https://elpais.com/noticias/sat/rss/", "https://feeds.elpais.com/mrss-s/list/ep/site/elpais.com/noticias/sat", "https://news.google.com/rss/search?q=SAT+site:elpais.com&hl=es-419&gl=MX&ceid=MX:es-419"]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": A, "Accept-Language": "es-MX"}), timeout=25)
        b = r.read(900000).decode("utf-8", "replace")
        print("OK", r.status, r.headers.get("content-type"), len(b), u)
        print("  feeds:", re.findall(r'<link[^>]+(?:rss|atom)[^>]*>', b)[:3])
        print("  items:", b.count("<item"), "| articles:", b.count("<article"))
        print("  titulos:", re.findall(r'<title>(?:<!\[CDATA\[)?([^<\]]{5,110})', b)[:6])
        i = b.find("<article")
        if i > 0: print("  ARTICULO:", re.sub(r"\s+", " ", b[i:i+1500]))
    except Exception as e:
        print("ERR", u, e)
