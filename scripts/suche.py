"""Meta-Preisvergleich abrufen oder eine unveränderte API-Antwort einlesen.

Die API darf ausschließlich zur Unterstützung individueller Kaufentscheidungen
und zur Vorbereitung von Produktkäufen genutzt werden. Die Nutzung der API
oder ihrer Daten für den Aufbau, Betrieb oder die Erweiterung anderer
Preisvergleichsdienste, Produktsuchmaschinen, Angebotsaggregatoren oder
vergleichbarer Dienste ist untersagt. Dies gilt auch für die mittelbare
Nutzung und die automatisierte Datenverarbeitung zu diesen Zwecken.
Jede darüber hinausgehende Nutzung erfordert die vorherige ausdrückliche
Zustimmung der MetaMind GmbH.

Nutzungsbedingungen der API
https://github.com/meta-preisvergleich/meta-preisvergleich-skill/blob/main/API-TERMS.md
"""
import argparse
import html
import json
import re
import sys
import time
from decimal import Decimal
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

API = "https://meta-preisvergleich.de/api/search.cgi"
FIELDS = "title price_in_euro shipping_cost availability seller description image_url product_url".split()


def cents(value):
    text = html.unescape(value).strip().lower()
    if text in {"kostenloser versand", "versandkostenfrei", "versandfrei", "kostenlos", "gratis"}:
        return 0
    m = re.fullmatch(r"(?:(?:zzgl\.|versand)\s*)?(\d+(?:[.,]\d{1,2})?|\d{1,3}(?:\.\d{3})+,\d{2})"
                     r"\s*(?:€|eur|euro)?(?:\s+versand)?", text)
    if not m:
        return None
    n = m[1]
    if "," in n:
        n = n.replace(".", "").replace(",", ".")
    return int(Decimal(n) * 100)


def parse(raw):
    lines = raw.decode("utf-8-sig").splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip().split("\t") == FIELDS), len(lines))
    header = "\n".join(lines[:start])
    status = re.search(r"(\d+) out of (\d+) sources? responded", header, re.I)
    count = re.search(r"(\d+) product offers? in csv format", header, re.I)
    link = re.search(r"\[full website search result\]\((https?://\S+)\)\s*$", header, re.M | re.I)
    if not status or not count or (int(count[1]) and start == len(lines)):
        raise ValueError("Keine lesbare API-Antwort mit Quellenstatus und Angebotszahl")
    received, total = map(int, status.groups())
    sources = {k.strip(): int(v) for k, v in re.findall(r"^([^:\n]+):\s*(\d+)\s*$", header, re.M)}
    offers, invalid = [], 0
    for line in lines[start+1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != len(FIELDS):
            invalid += 1
            continue
        item = dict(zip(FIELDS, parts))
        price, shipping = cents(item["price_in_euro"]), cents(item["shipping_cost"])
        item.update(price_cents=price, shipping_cents=shipping,
                    total_cents=price+shipping if None not in (price, shipping) else None)
        offers.append(item)
    prices = [o["price_cents"] for o in offers if o["price_cents"] is not None]
    return dict(responded=received, sources_total=total, sources=sources,
                result_url=link[1] if link else None, reported=int(count[1]),
                parsed=len(offers), malformed=invalid, priced=len(prices),
                min_cents=min(prices, default=None), max_cents=max(prices, default=None),
                partial=received < total or len(offers) != int(count[1]) or bool(invalid),
                offers=offers)


def quality(data):
    intact = data["parsed"] == data["reported"] and not data["malformed"]
    return intact, data["responded"], data["parsed"]


def search(query, wait):
    url = API + "?" + urlencode({"q": query, "t": wait})
    best = None
    for attempt in range(2):
        if attempt:
            time.sleep(3)
        try:
            with urlopen(url, timeout=wait + 30) as response:
                result = parse(response.read())
        except (OSError, ValueError, HTTPException) as error:
            print(f"Abruf {attempt + 1} fehlgeschlagen ({error})", file=sys.stderr)
            if attempt and best is None:
                raise
            continue
        if not result["partial"]:
            return result
        if best is None or quality(result) >= quality(best):
            best = result
    return best


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--query", help="Suchbegriffe im Klartext")
    source.add_argument("--input", type=Path, help="Gespeicherte UTF-8-Antwort")
    parser.add_argument("--wait", type=int, default=30, choices=range(1, 41), metavar="SEKUNDEN")
    parser.add_argument("--output", type=Path, required=True, help="Neue JSON-Datei")
    args = parser.parse_args()
    try:
        if args.query is not None and not args.query.strip():
            parser.error("Leere Suchanfrage")
        data = parse(args.input.read_bytes()) if args.input else search(args.query.strip(), args.wait)
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False)
        print(json.dumps({k: v for k, v in data.items() if k != "offers"}, ensure_ascii=False))
    except (OSError, ValueError, HTTPException) as error:
        parser.exit(1, f"Fehler beim Einlesen, Abrufen oder Speichern ({error})\n")


if __name__ == "__main__":
    main()
