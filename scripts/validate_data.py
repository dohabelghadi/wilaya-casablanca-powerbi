"""Independently reproduce the 24 documented unfiltered KPI checks from Excel.
This is not a Power BI/DAX execution engine. Uses only original training workbooks.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
from pathlib import Path
from statistics import mean
from openpyxl import load_workbook
from openpyxl.utils.datetime import from_excel

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "Donnees_Formation_PowerBI_Wilaya"
SERVICES = {
    "DCT": ("dct", "collectivités territoriales", "div collectivités territoriales"),
    "DAI": ("dai", "affaires intérieures", "div. affaires intérieures"),
    "DBM": ("dbm", "budget et marchés", "budget & marchés"),
    "DRH": ("drh", "rh", "ressources humaines"),
    "DAS": ("das", "action sociale"),
    "DAEC": ("daec", "affaires économiques", "affaires economiques"),
    "DUE": ("due", "urbanisme", "urbanisme et environnement"),
    "DSI": ("dsi", "informatique", "systèmes d'information"),
    "BOC": ("boc", "bureau d'ordre central"),
    "SCJ": ("scj", "juridique", "affaires juridiques"),
}
SERVICE_LOOKUP = {v: k for k, vs in SERVICES.items() for v in vs}
QUARTERS = [f"{year}-T{q}" for year in (2024, 2025) for q in range(1, 5)]
EXPECTED = {
    "Nombre courriers": 7186, "Courriers entrants": 5138,
    "Courriers en instance": 344, "Taux instances (%)": 6.7,
    "Délai moyen courrier (j)": 11.3, "Réclamations reçues": 5662,
    "Réclamations en cours": 256, "Réclamations traitées": 5406,
    "Taux de traitement (%)": 95.5, "Délai moyen réclamations (j)": 12.1,
    "Part portail Chikaya (%)": 45.3, "Nombre projets": 120,
    "Budget prévu (MDH)": 2259.0, "Montant engagé (MDH)": 1775.6,
    "Taux engagement (%)": 78.6, "Projets en retard": 26,
    "Budget projets retard (MDH)": 571.4, "Avancement moyen (%)": 79.0,
    "Projets achevés": 48, "Projets en cours": 46,
    "Alerte instances": "alerte", "Alerte délai courrier": "alerte",
    "Alerte traitement": "OK", "Alerte projets": "alerte",
}


def clean(value):
    return "".join(c for c in str(value) if c.isprintable()).strip() if value is not None else None


def date(value):
    if value is None or value == "":
        return None
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    if isinstance(value, (int, float)):
        result = from_excel(value)
        if isinstance(result, dt.datetime):
            return result.date()
        raise ValueError(f"Invalid Excel date: {value!r}")
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(str(value).strip(), fmt).date()
        except ValueError:
            pass
    raise ValueError(f"Unsupported date: {value!r}")


def delay(start, end):
    start, end = date(start), date(end)
    return (end - start).days if start is not None and end is not None else None


def ratio(a, b):
    return a / b * 100 if b else 0


def read_sheet(path, sheet):
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        values = wb[sheet].values
        headers = next(values)
        return [dict(zip(headers, row)) for row in values if any(v is not None for v in row)]
    finally:
        wb.close()


def unique_rows(rows, key):
    seen = {}
    for row in rows:
        v = row[key]
        if not v:
            raise ValueError(f"Missing identifier: {key}")
        if v in seen and row != seen[v]:
            raise ValueError(f"Conflicting duplicate identifier: {v}")
        seen.setdefault(v, row)
    return list(seen.values())


def average(values):
    return mean(v for v in values if v is not None)


def grouped_channel(channel):
    return channel if channel in ("Portail Chikaya", "Bureau d'accueil", "Courrier") else "Autres canaux"


def require(cond, message):
    if not cond:
        raise ValueError(message)


def audit(data=DATA):
    raw = read_sheet(data / "01_Bureau_ordre/Registre_bureau_ordre_2024_2025.xlsx", "Registre")
    letters = unique_rows(raw, "N° d'ordre")
    monthly = {}
    complaints = []
    for path in sorted((data / "02_Reclamations").glob("Reclamations_*.xlsx")):
        records = read_sheet(path, "Réclamations")
        monthly[path.name] = len(records)
        complaints.extend(records)
    require(len(monthly) == 12, "Expected twelve monthly workbooks")
    require(len(unique_rows(complaints, "N° réclamation")) == len(complaints), "Duplicate complaints")
    projects = read_sheet(data / "03_Projets/Suivi_projets_2024_2025.xlsx", "Projets")
    require(len(unique_rows(projects, "Code projet")) == len(projects), "Duplicate projects")
    ref = data / "04_Referentiels/Referentiels.xlsx"
    prefecture = "Préfecture d'arrondissement"
    key_sets = {
        "services": {r["Code service"] for r in read_sheet(ref, "Services")},
        "prefectures": {r[prefecture] for r in read_sheet(ref, "Prefectures")},
        "categories": {r["Catégorie"] for r in read_sheet(ref, "Categories_reclamation")},
        "sectors": {r["Secteur"] for r in read_sheet(ref, "Secteurs")},
    }
    key_sets["prefectures"].add("Non renseignée")
    key_sets["categories"].add("Non renseignée")
    for r in letters:
        r["Code service"] = SERVICE_LOOKUP.get((clean(r["Service destinataire"]) or "").lower())
        r["Délai réponse"] = delay(r["Date d'enregistrement"], r["Date de réponse"])
    for r in complaints:
        r[prefecture] = clean(r[prefecture]) or "Non renseignée"
        r["Catégorie"] = clean(r["Catégorie"]) or "Non renseignée"
        r["Canal regroupé"] = grouped_channel(r["Canal"])
        r["Délai réponse"] = delay(r["Date de dépôt"], r["Date de réponse"])
    key_checks = {
        "courriers_services": all(r["Code service"] in key_sets["services"] for r in letters),
        "reclamations_services": all(r["Service traitant"] in key_sets["services"] for r in complaints),
        "reclamations_prefectures": all(r[prefecture] in key_sets["prefectures"] for r in complaints),
        "reclamations_categories": all(r["Catégorie"] in key_sets["categories"] for r in complaints),
        "projets_services": all(r["Service suiveur"] in key_sets["services"] for r in projects),
        "projets_prefectures": all(r[prefecture] in key_sets["prefectures"] for r in projects),
        "projets_sectors": all(r["Secteur"] in key_sets["sectors"] for r in projects),
        "calendar_courriers": all(dt.date(2024,1,1) <= date(r["Date d'enregistrement"]) <= dt.date(2025,12,31) for r in letters),
        "calendar_reclamations": all(dt.date(2024,1,1) <= date(r["Date de dépôt"]) <= dt.date(2025,12,31) for r in complaints),
    }
    require(all(key_checks.values()), f"Unmatched dimension keys: {key_checks}")
    require(all(r["Délai réponse"] is None or r["Délai réponse"] >= 0 for r in letters + complaints), "Negative delay")
    incoming = [r for r in letters if r["Sens"] == "Entrant"]
    pending = [r for r in incoming if r["Statut"] == "En instance"]
    processed = [r for r in incoming if r["Statut"] == "Traité"]
    active_complaints = sum(r["Suite donnée"] == "En cours" for r in complaints)
    done_complaints = len(complaints) - active_complaints
    channels = collections.Counter(r["Canal regroupé"] for r in complaints)
    statuses = collections.Counter(r["Statut au 31/12/2025"] for r in projects)
    late = [r for r in projects if r["Statut au 31/12/2025"] == "En retard"]
    budget = sum(r["Budget prévu (MDH)"] for r in projects)
    committed = sum(r["Montant engagé (MDH)"] for r in projects)
    avg_letters = average(r["Délai réponse"] for r in processed)
    avg_complaints = average(r["Délai réponse"] for r in complaints)
    treatment = ratio(done_complaints, len(complaints))
    quarter_stats = {}
    for q in QUARTERS:
        vals = [r[f"Avancement {q} (%)"] for r in projects if r[f"Avancement {q} (%)"] is not None]
        require(all(0 <= v <= 100 for v in vals), "Quarterly progress outside 0–100")
        quarter_stats[q] = {"observations": len(vals), "mean_progress_pct": round(mean(vals), 4), "zero_observations": vals.count(0)}
    actual = dict(zip(EXPECTED, [
        len(letters), len(incoming), len(pending), ratio(len(pending), len(incoming)),
        avg_letters, len(complaints), active_complaints, done_complaints, treatment,
        avg_complaints, ratio(channels["Portail Chikaya"], len(complaints)),
        len(projects), budget, committed, ratio(committed, budget), len(late),
        sum(r["Budget prévu (MDH)"] for r in late),
        quarter_stats["2025-T4"]["mean_progress_pct"],
        statuses["Achevé"], statuses["En cours"],
        "alerte" if len(pending) > 300 else "OK",
        "alerte" if avg_letters > 10 else "OK",
        "alerte" if treatment < 95 else "OK",
        "alerte" if len(late) > 20 else "OK",
    ], strict=True))
    checks = [{
        "indicator": name, "expected": expected,
        "actual": round(actual[name], 1) if isinstance(expected, float) else actual[name],
        "pass": (round(actual[name], 1) if isinstance(expected, float) else actual[name]) == expected,
    } for name, expected in EXPECTED.items()]
    return {
        "scope": "Independent workbook-only recalculation; no Power BI runtime execution",
        "source_workbooks": 3 + len(monthly),
        "checks_passed": sum(x["pass"] for x in checks), "checks_total": len(checks),
        "checks": checks,
        "source_quality": {
            "raw_letters": len(raw), "unique_letters": len(letters), "identical_duplicates_removed": len(raw)-len(letters),
            "letter_registered_dates_text": sum(isinstance(r["Date d'enregistrement"], str) for r in letters),
            "complaints": len(complaints), "monthly_file_rows": monthly,
            "complaints_unknown_prefecture": sum(r[prefecture] == "Non renseignée" for r in complaints),
            "complaints_unknown_category": sum(r["Catégorie"] == "Non renseignée" for r in complaints),
            "complaints_unknown_channel": sum(r["Canal"] is None for r in complaints),
            "projects": len(projects), "quarterly_observations": sum(v["observations"] for v in quarter_stats.values()),
            "quarterly_missing": len(projects)*len(QUARTERS)-sum(v["observations"] for v in quarter_stats.values()),
            "dimension_key_checks": key_checks,
            "exact_mean_letter_delay_days": round(avg_letters, 6),
            "exact_mean_complaint_delay_days": round(avg_complaints, 6),
            "channels": dict(channels), "quarterly_progress": quarter_stats,
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit(args.data)
    payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(f'{result["checks_passed"]}/{result["checks_total"]} KPI checks passed')
    for check in result["checks"]:
        print(f'{"PASS" if check["pass"] else "FAIL"}  {check["indicator"]}: {check["actual"]} (expected {check["expected"]})')
    raise SystemExit(0 if result["checks_passed"] == result["checks_total"] else 1)
