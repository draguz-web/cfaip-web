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


def indicadores_dof():
    try:
        pagina = bajar("https://www.dof.gob.mx/indicadores.php").decode("utf-8", "ignore")
    except Exception as e:
        print(f"DOF indicadores sin respuesta: {e}")
        return {}
    texto = re.sub(r"<[^>]+>", " ", pagina)
    texto = re.sub(r"&nbsp;|\s+", " ", texto)
    buscar = {
        "USD": (r"D[OÓ]LAR", 10, 40),
        "UDI": (r"UDIS?", 5, 15),
        "TIIE28": (r"TIIE\D{0,20}28", 1, 25),
    }
    valores = {}
    for clave, (etiqueta, minimo, maximo) in buscar.items():
        for m in re.finditer(etiqueta + r"[^0-9]{0,80}?(\d{1,2}\.\d{2,6})", texto, re.I):
            v = float(m.group(1))
            if minimo < v < maximo:
                valores[clave] = v
                break
    print(f"DOF indicadores: {valores}")
    return valores


def uma_inegi():
    try:
        pagina = bajar("https://www.inegi.org.mx/temas/uma/").decode("utf-8", "ignore")
    except Exception as e:
        print(f"INEGI sin respuesta: {e}")
        return None
    texto = re.sub(r"<[^>]+>", " ", pagina)
    m = re.search(r"[Dd]iari[oa]\D{0,60}?\$?\s?(\d{2,3}\.\d{2})", texto)
    if m and 80 < float(m.group(1)) < 250:
        return float(m.group(1))
    print("INEGI: no se encontró la UMA.")
    return None


def mercados():
    ids = [("pax-gold", "ORO", "Oro (onza)"), ("bitcoin", "BTC", "Bitcoin"), ("ethereum", "ETH", "Ethereum"), ("solana", "SOL", "Solana")]
    try:
        datos = leer("https://api.coingecko.com/api/v3/simple/price?ids=" + ",".join(i for i, _, _ in ids) + "&vs_currencies=mxn&include_24hr_change=true")
    except Exception as e:
        print(f"CoinGecko sin respuesta: {e}")
        return []
    salida = []
    for i, clave, nombre in ids:
        d = datos.get(i) or {}
        if d.get("mxn"):
            cambio = d.get("mxn_24h_change")
            salida.append({"clave": clave, "nombre": nombre, "valor": round(d["mxn"], 2), "cambio": None if cambio is None else round(cambio, 2), "formato": "pesos0"})
    print(f"CoinGecko: {len(salida)} precios")
    return salida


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
    indicadores = indicadores_dof()
    if not dof and indicadores.get("USD"):
        dof = {"fecha": date.today().isoformat(), "valor": round(indicadores["USD"], 4), "cambio": None}
    if dof:
        if not salida:
            salida = {"fecha": dof["fecha"], "fuente": "", "monedas": []}
        salida["monedas"] = [m for m in salida["monedas"] if m["clave"] != "USD"]
        salida["monedas"].insert(0, {"clave": "USD", "nombre": "Dólar", "valor": dof["valor"], "cambio": dof["cambio"]})
        salida["fuente"] = "Diario Oficial de la Federación (dólar)" + (" y " + salida["fuente"] + " (demás monedas)" if salida["fuente"] else "")
    extras = []
    if indicadores.get("UDI"):
        extras.append({"clave": "UDI", "nombre": "UDI", "valor": round(indicadores["UDI"], 6), "formato": "pesos4"})
    if indicadores.get("TIIE28"):
        extras.append({"clave": "TIIE28", "nombre": "TIIE 28 días", "valor": round(indicadores["TIIE28"], 4), "formato": "porcentaje"})
    uma = uma_inegi()
    if uma:
        extras.append({"clave": "UMA", "nombre": "UMA diaria", "valor": uma, "formato": "pesos"})
    otros = mercados()
    if not salida and not extras and not otros:
        print("Sin tipo de cambio; se conserva el archivo anterior.")
        return
    salida = salida or {"fecha": date.today().isoformat(), "fuente": "", "monedas": []}
    salida["indicadores"] = extras
    salida["mercados"] = otros
    fuentes = []
    if dof or extras[:2]:
        fuentes.append("DOF")
    if any(m["clave"] != "USD" for m in salida["monedas"]):
        fuentes.append("Banco Central Europeo")
    if uma:
        fuentes.append("INEGI")
    if otros:
        fuentes.append("CoinGecko")
    salida["nota"] = "Valores en pesos mexicanos. Oro y cripto: variación en 24 horas. Fuentes: " + ", ".join(fuentes) + "." if fuentes else ""
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(salida['monedas'])} monedas y {len(extras)} indicadores guardados ({salida['fuente']}, {salida['fecha']}).")


if __name__ == "__main__":
    main()
