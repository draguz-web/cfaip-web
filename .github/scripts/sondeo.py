import json, urllib.request
UA = {"User-Agent": "Mozilla/5.0"}
for u in ["https://sidof.segob.gob.mx/dof/sidof/indicadores/",
          "https://sidof.segob.gob.mx/dof/sidof/indicadores/158/25-11-2026/07-12-2026",
          "https://sidof.segob.gob.mx/dof/sidof/indicadores/158/25-11-2026/07-12-2026/",
          "https://sidof.segob.gob.mx/dof/sidof/indicadores/tipoIndicador/158/25-11-2026/07-12-2026"]:
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
            print("OK", u, r.read(3000).decode("utf-8", "ignore"))
    except Exception as e:
        print("ERR", u, e)
