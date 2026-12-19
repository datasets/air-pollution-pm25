"""Build annual mean fine particulate matter (PM2.5) by country, WHO region, World Bank income group and world from
the WHO Global Health Observatory (GHO) OData API, indicator SDGPM25 (SDG 11.6.2): modelled annual mean
concentration of PM2.5 in micrograms per cubic metre, with a lower and upper bound, by residence area.

Writes data/pm25-by-country.csv (all areas combined), data/pm25-by-area.csv (urban, rural, cities, towns)
and data/pm25-regions.csv (regions, income groups, world; all areas combined). Standard library only.
Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ghoapi.azureedge.net/api/"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
AREAS = {"RESIDENCEAREATYPE_URB": "Urban", "RESIDENCEAREATYPE_RUR": "Rural",
         "RESIDENCEAREATYPE_CITY": "Cities", "RESIDENCEAREATYPE_TOWN": "Towns"}
TOTAL = "RESIDENCEAREATYPE_TOTL"
GROUPS = {"GLOBAL": "World", "REGION": "WHO region", "WORLDBANKINCOMEGROUP": "World Bank income group"}


def get(path):
    req = urllib.request.Request(API + path, headers={"User-Agent": UA})
    return json.load(urllib.request.urlopen(req, timeout=180))


def names(dim):
    return {c["Code"]: c["Title"] for c in get(f"DIMENSION/{dim}/DimensionValues")["value"]}


def r2(x):
    return "" if x is None else round(x, 2)


def main():
    countries = names("COUNTRY")
    groups = {**names("REGION"), **names("WORLDBANKINCOMEGROUP"), "GLOBAL": "World"}
    rows = [r for r in get("SDGPM25")["value"] if r["NumericValue"] is not None]
    assert len(rows) > 15000, len(rows)
    by_country, by_area, regions = [], [], []
    for r in rows:
        kind, code, area = r["SpatialDimType"], r["SpatialDim"], r["Dim1"]
        vals = [r2(r["NumericValue"]), r2(r["Low"]), r2(r["High"])]
        if kind == "COUNTRY":
            name = countries.get(code, code)
            if area == TOTAL:
                by_country.append([name, code, r["ParentLocation"] or "", r["TimeDim"], *vals])
            elif area in AREAS:
                by_area.append([name, code, r["TimeDim"], AREAS[area], *vals])
        elif kind in GROUPS and area == TOTAL:
            regions.append([groups.get(code, code), code, GROUPS[kind], r["TimeDim"], *vals])
    by_country.sort(key=lambda r: (r[0], r[3]))
    by_area.sort(key=lambda r: (r[0], r[2], list(AREAS.values()).index(r[3])))
    order = list(GROUPS.values())
    regions.sort(key=lambda r: (order.index(r[2]), r[0], r[3]))
    assert len({r[1] for r in by_country}) > 200 and regions
    head = ["pm25", "pm25_low", "pm25_high"]
    for name, header, data in [
        ("pm25-by-country", ["country", "iso3", "who_region", "year", *head], by_country),
        ("pm25-by-area", ["country", "iso3", "year", "area", *head], by_area),
        ("pm25-regions", ["region", "code", "group", "year", *head], regions),
    ]:
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(data)
    print(f"{len(by_country)} country-years, {len(by_area)} country-area-years, {len(regions)} region-years")


if __name__ == "__main__":
    main()
