import json
import os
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


def leer(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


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
    if not salida:
        print("Sin tipo de cambio; se conserva el archivo anterior.")
        return
    os.makedirs(os.path.dirname(SALIDA) or ".", exist_ok=True)
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(f"{len(salida['monedas'])} monedas guardadas ({salida['fuente']}, {salida['fecha']}).")


if __name__ == "__main__":
    main()
