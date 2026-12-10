#!/usr/bin/env python3
"""GeoIAN · Pipeline de tiendas Cencosud en Chile.

Consulta OpenStreetMap (Overpass API), clasifica cada tienda por marca,
le asigna región con un punto-en-polígono y escribe data/tiendas.json.
Solo reescribe el archivo si los datos cambiaron (el workflow hace commit si hay diff).
"""
import json
import re
import unicodedata
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from shapely.geometry import Point, shape
from shapely.prepared import prep

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "tiendas.json"
REG = ROOT / "data" / "regiones.geojson"
ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]

MALLS = (
    "Cenco |Costanera Center|Alto Las Condes|Florida Center|Portal La Dehesa|Portal Ñuñoa|"
    "Portal La Reina|Portal El Llano|Portal Rancagua|Portal Temuco|Portal Osorno|Portal Belloto"
)
QUERY = f"""[out:json][timeout:180];
area["ISO3166-1"="CL"][admin_level=2]->.a;
(
  nwr["shop"]["brand"~"^(Jumbo|Santa Isabel|Par[ií]s|PAR[IÍ]S|Easy|Spid)$"](area.a);
  nwr["shop"~"^(supermarket|department_store|doityourself|hardware|convenience|mall)$"]["name"~"^(Jumbo|Santa Isabel|Par[ií]s|PAR[IÍ]S|Easy|Spid)"](area.a);
  nwr["shop"="mall"]["operator"~"Cencosud"](area.a);
  nwr["shop"="mall"]["name"~"{MALLS}"](area.a);
);
out center tags;"""

RULES = [
    ("mall", lambda t: t.get("shop") == "mall"),
    ("jumbo", lambda t: re.match(r"^jumbo", _n(t))),
    ("santaisabel", lambda t: re.match(r"^santa isabel", _n(t))),
    ("paris", lambda t: re.match(r"^paris", _n(t)) and t.get("shop") in ("department_store", "clothes", "mall", "yes", None)),
    ("easy", lambda t: re.match(r"^easy", _n(t)) and t.get("shop") in ("doityourself", "hardware", "yes", "garden_centre", None)),
    ("spid", lambda t: re.match(r"^spid", _n(t))),
]


def _n(t):
    n = (t.get("brand") or t.get("name") or "").strip().lower()
    return unicodedata.normalize("NFD", n).encode("ascii", "ignore").decode()


def clasificar(tags):
    for marca, regla in RULES:
        if regla(tags):
            return marca
    return None


def overpass():
    for url in ENDPOINTS:
        for intento in range(3):
            try:
                r = requests.post(url, data={"data": QUERY}, timeout=240,
                                  headers={"User-Agent": "GeoIAN-pipeline (github.com/ayam-arias)"})
                r.raise_for_status()
                return r.json()["elements"]
            except Exception as e:  # noqa: BLE001
                print(f"[aviso] {url} intento {intento + 1}: {e}", file=sys.stderr)
                time.sleep(10 * (intento + 1))
    raise SystemExit("No fue posible consultar Overpass")


def main():
    geoms = [(f["properties"]["region"], shape(f["geometry"]))
             for f in json.loads(REG.read_text(encoding="utf-8"))["features"]]
    regiones = [(n, prep(g)) for n, g in geoms]
    tiendas, vistos = [], set()
    for el in overpass():
        t = el.get("tags", {})
        marca = clasificar(t)
        lat = el.get("lat") or el.get("center", {}).get("lat")
        lon = el.get("lon") or el.get("center", {}).get("lon")
        if not marca or lat is None:
            continue
        clave = (marca, round(lat, 4), round(lon, 4))
        if clave in vistos:
            continue
        vistos.add(clave)
        p = Point(lon, lat)
        region = next((n for n, g in regiones if g.contains(p)), None)
        if region is None:  # punto costero fuera del contorno simplificado: región más cercana (≤ ~25 km)
            n, g = min(geoms, key=lambda x: x[1].distance(p))
            region = n if g.distance(p) < 0.25 else "Sin región"
        tiendas.append({
            "id": f"{el['type'][0]}{el['id']}",
            "marca": marca,
            "nombre": t.get("name") or t.get("brand") or marca.title(),
            "lat": round(lat, 6),
            "lon": round(lon, 6),
            "comuna": t.get("addr:city") or t.get("addr:municipality") or "",
            "direccion": " ".join(x for x in (t.get("addr:street"), t.get("addr:housenumber")) if x),
            "horario": t.get("opening_hours", ""),
            "region": region,
        })
    tiendas.sort(key=lambda x: (x["marca"], x["region"], x["nombre"]))
    previo = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    if previo.get("tiendas") == tiendas:
        print("Sin cambios")
        return
    OUT.write_text(json.dumps({
        "generado": datetime.now(ZoneInfo("America/Santiago")).isoformat(timespec="seconds"),
        "fuente": "© OpenStreetMap contributors (ODbL) vía Overpass API",
        "total": len(tiendas),
        "tiendas": tiendas,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Escritas {len(tiendas)} tiendas")


if __name__ == "__main__":
    main()
