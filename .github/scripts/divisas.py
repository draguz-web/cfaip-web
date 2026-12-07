import json
import os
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


SIDOF = "https://sidof.segob.gob.mx/dof/sidof/indicadores/"


def numero(v):
    try:
        return float(str(v).replace("%", "").replace(",", "").strip())
    except ValueError:
        return None


def dolar_dof():
    hoy = date.today()
    desde = (hoy - timedelta(days=12)).strftime("%d-%m-%Y")
    try:
        datos = leer(f"{SIDOF}158/{desde}/{hoy.strftime('%d-%m-%Y')}")
    except Exception as e:
        print(f"DOF (dólar) sin respuesta: {e}")
        return None
    valores = {}
    for i in datos.get("ListaIndicadores") or []:
        v = numero(i.get("valor"))
        d, m, a = (i.get("fecha") or "--").split("-")
        if v and 10 < v < 40:
            valores[f"{a}-{m}-{d}"] = v
    if not valores:
        print("DOF: sin valores del dólar.")
        return None
    dias = sorted(valores)
    valor = valores[dias[-1]]
    previo = valores[dias[-2]] if len(dias) > 1 else None
    cambio = round((valor / previo - 1) * 100, 2) if previo else None
    return {"fecha": dias[-1], "valor": round(valor, 4), "cambio": cambio}


def indicadores_dof():
    try:
        datos = leer(SIDOF)
    except Exception as e:
        print(f"DOF indicadores sin respuesta: {e}")
        return {}
    tipos = {158: ("USD", 10, 40), 159: ("UDI", 5, 15), 165: ("TIIE28", 1, 25)}
    valores = {}
    for i in datos.get("ListaIndicadores") or []:
        t = tipos.get(i.get("codTipoIndicador"))
        v = numero(i.get("valor"))
        if t and v and t[1] < v < t[2]:
            valores[t[0]] = v
    print(f"DOF indicadores: {valores}")
    return valores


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
    if otros:
        fuentes.append("CoinGecko")
    salida["nota"] = "Valores en pesos mexicanos. Oro y cripto: variación en 24 horas. Fuentes: " + ", ".join(fuentes) + "." if fuentes else ""
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(salida['monedas'])} monedas y {len(extras)} indicadores guardados ({salida['fuente']}, {salida['fecha']}).")


if __name__ == "__main__":
    main()
