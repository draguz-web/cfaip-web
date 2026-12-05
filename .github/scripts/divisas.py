import json
import os
import re
import sys
import urllib.request
from datetime import date, timedelta

MONEDAS = [
    ("USD", "Dólar"),
    ("EUR", "Euro"),
    ("CAD", "Dólar canadiense"),
    ("GBP", "Libra esterlina"),
    ("CNY", "Yuan chino"),
]
SALIDA = sys.argv[1] if len(sys.argv) > 1 else "vista-previa/noticias/divisas.json"
CLAVES = ",".join(c for c, _ in MONEDAS)


def bajar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def leer(url):
    return json.loads(bajar(url))


def dolar_dof():
    hoy = date.today()
    desde = (hoy - timedelta(days=12)).strftime("%d/%m/%Y")
    hasta = hoy.strftime("%d/%m/%Y")
    try:
        pagina = bajar(f"https://www.dof.gob.mx/indicadores_detalle.php?cod_tipo_indicador=158&dfecha={desde}&hfecha={hasta}").decode("utf-8", "ignore")
    except Exception as e:
        print(f"DOF sin respuesta: {e}")
        return None
    filas = re.findall(r"(\d{2})[-/](\d{2})[-/](\d{4})\D{1,200}?(\d{2}\.\d{4,6})", pagina, re.S)
    valores = {}
    for d, m, a, v in filas:
        if 10 < float(v) < 40:
            valores[f"{a}-{m}-{d}"] = float(v)
    if not valores:
        print("DOF: no se encontró el tipo de cambio en la página.")
        return None
    dias = sorted(valores)
    valor = valores[dias[-1]]
    previo = valores[dias[-2]] if len(dias) > 1 else None
    cambio = round((valor / previo - 1) * 100, 2) if previo else None
    return {"fecha": dias[-1], "valor": round(valor, 4), "cambio": cambio}


def del_bce():
    inicio = (date.today() - timedelta(days=10)).isoformat()
    for base in ("https://api.frankfurter.dev/v1", "https://api.frankfurter.app"):
        try:
            datos = leer(f"{base}/{inicio}..?base=MXN&symbols={CLAVES}")
        except Exception as e:
            print(f"{base} sin respuesta: {e}")
            continue
        dias = sorted(datos.get("rates") or {})
        if not dias:
            continue
        hoy = datos["rates"][dias[-1]]
        ayer = datos["rates"][dias[-2]] if len(dias) > 1 else {}
        monedas = []
        for clave, nombre in MONEDAS:
            if not hoy.get(clave):
                continue
            valor = 1 / hoy[clave]
            cambio = (valor / (1 / ayer[clave]) - 1) * 100 if ayer.get(clave) else None
            monedas.append({"clave": clave, "nombre": nombre, "valor": round(valor, 4), "cambio": None if cambio is None else round(cambio, 2)})
        if monedas:
            return {"fecha": dias[-1], "fuente": "Banco Central Europeo", "monedas": monedas}
    return None


def de_respaldo():
    try:
        datos = leer("https://open.er-api.com/v6/latest/MXN")
    except Exception as e:
        print(f"open.er-api sin respuesta: {e}")
        return None
    tasas = datos.get("rates") or {}
    monedas = [{"clave": c, "nombre": n, "valor": round(1 / tasas[c], 4), "cambio": None} for c, n in MONEDAS if tasas.get(c)]
    return {"fecha": date.today().isoformat(), "fuente": "ExchangeRate-API", "monedas": monedas} if monedas else None


def main():
    salida = del_bce() or de_respaldo()
    dof = dolar_dof()
    if dof:
        if not salida:
            salida = {"fecha": dof["fecha"], "fuente": "", "monedas": []}
        salida["monedas"] = [m for m in salida["monedas"] if m["clave"] != "USD"]
        salida["monedas"].insert(0, {"clave": "USD", "nombre": "Dólar", "valor": dof["valor"], "cambio": dof["cambio"]})
        salida["fuente"] = "Diario Oficial de la Federación (dólar)" + (" y " + salida["fuente"] + " (demás monedas)" if salida["fuente"] else "")
    if not salida:
        print("Sin tipo de cambio; se conserva el archivo anterior.")
        return
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(salida['monedas'])} monedas guardadas ({salida['fuente']}, {salida['fecha']}).")


if __name__ == "__main__":
    main()
