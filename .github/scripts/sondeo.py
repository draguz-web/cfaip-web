import re, ssl, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
URLS = [
 "https://dof.gob.mx/indicadores.php",
 "https://www.dof.gob.mx/indicadores.php",
 "http://www.dof.gob.mx/indicadores.php",
 "https://sidof.segob.gob.mx/dof/sidof/indicadores/",
 "https://sidofqa.segob.gob.mx/dof/sidof/indicadores/",
 "https://www.inegi.org.mx/temas/uma/",
 "https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml/INDICATOR/",
 "https://www.banxico.org.mx/tipcamb/tipCamMIAction.do",
 "https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?sector=18&accion=consultarCuadro&idCuadro=CF101&locale=es",
]
for u in URLS:
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
            b = r.read(600000).decode("utf-8", "ignore")
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", b))
        print("OK", u, len(b))
        for k in ["DOLAR", "Dólar", "UDI", "TIIE", "UMA", "diario", "Diario"]:
            for m in list(re.finditer(k, t))[:3]:
                print("   ", k, "->", t[max(0, m.start()-60):m.start()+160])
        print("   HEAD:", t[:400])
    except Exception as e:
        print("ERR", u, e)
