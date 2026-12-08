import urllib.request, re, sys
A = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for u in sys.argv[1:]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": A, "Accept-Language": "es-MX"}), timeout=25)
        b = r.read(800000).decode("utf-8", "replace")
        print("OK", r.status, r.headers.get("content-type"), len(b), u)
        print("  feeds:", re.findall(r'<link[^>]+(?:rss|atom)[^>]*>', b)[:3])
        print("  og:image:", re.findall(r'og:image"?\s+content="([^"]+)', b)[:2])
        print("  items:", b.count("<item"), "| a hrefs:", len(re.findall(r'href="([^"]+)"', b)))
        print("  muestra:", [x for x in re.findall(r'href="([^"]*(?:comunicad|noticias/)[^"]*)"', b)][:8])
        print("  titulos:", re.findall(r'<title>([^<]{5,120})</title>', b)[:6])
    except Exception as e:
        print("ERR", e, u)
