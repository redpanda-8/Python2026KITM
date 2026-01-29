""" Registracijų validavimo sistema (CSV -> TXT)"""
#Nuskaityti vartotoju duomenis is pateikto CSV failo, atlikti duomenu validacija ir dublikatu tikrinima, o rezultatus pateikti sugeneruotam TXT.

# leidzia skaityti CSV faila kaip lentele
# collections > Counter > kiek kart pasikartoja vardai + kurios klaidos dazniausios
# datetime > dbr data
# sys - kad paimti failu pavadinimus is komandin eilutes
import csv
import collections
import datetime
import sys
ENCODINGS = ["utf-8-sig", "utf-8", "cp1257"]
SPECIAL = set("!@#$%^&*") #leistini special simboliai slaptazodyje

# RETURN TRUE, jei: reikšmė yra None / arba tai empty tekstas / arba tik tarpai " "
def is_blank(s: object) -> bool:
    return s is None or str(s).strip() == ""

#Nuskaito CSV ir grazina irasus kaip list[dict], pridedama 'eilute' ir 'klaidos'
#pavercia kiekviena eilut i dict, prideda eil nr
def read_csv_rows(path: str):
    last_err = None
    for enc in ENCODINGS:
        try:
            with open(path, "r", encoding=enc, newline="") as f:
                reader = csv.DictReader(f) #DictReader naudoja pirma CSV eilut kaip raktus
                rows = []
                #pirms tikras vartotojas yra 2 eilut - rodyti tikra CSV eilut nr
                for lineno, row in enumerate(reader, start=2):  # start=2 NES 1 eilute = antraste
                    rows.append(
                        {
                            "eilute": lineno,
                            "vardas": (row.get("vardas") or ""),
                            "email": (row.get("email") or ""),
                            "slaptazodis": (row.get("slaptazodis") or ""),
                            "amzius": (row.get("amzius") or ""),
                            "miestas": (row.get("miestas") or ""),
                            "telefonas": (row.get("telefonas") or ""),
                            #kaupsime visas klaidas, kurias rasime vienam vartotojui
                            "klaidos": [],
                        }
                    )
            return rows, enc #kai suveikia koduotes RETURN - visi nuskaityti vartotojai (list of dict) + kuri koduote
        except Exception as e: #JEI NEpavyksta su viena koduote
            last_err = e       #issisaugom paskutine klaida
    raise last_err             #JEI nei viena koduote netinka ISEIK IS FOR ir ismesk klaida, kad nesitestu su None

#privalomi laukai
def validate_required(rec, errors):
    for field in ["vardas", "email", "slaptazodis", "amzius"]:
        #rec yra dict {"vardas": "Jonas", <...>} - get("email") grazina ""
        #apsauga kai CSV neturi stulpelio ar jis tuscias/nera duomenu
        #tikrina ar None / "" / " "
        if is_blank(rec.get(field, "")):
            #automatiskai generuoja klaidas {kokio field reiksme}
            errors.append(f"tuscias_{field}")


def validate_email(email, errors):
    if is_blank(email):
        return
    email = str(email).strip()

    # if (
    #     " " in email
    #     or email.count("@") != 1
    #     or email.startswith(("@", "."))
    #     or email.endswith(("@", "."))
    # ):
    #     errors.append("neteisingas_email")
    #     return
    
    if " " in email or email.count("@") != 1: #turi bti tik viena @
        errors.append("neteisingas_email")
        return

    if email.startswith("@") or email.endswith("@") or email.startswith(".") or email.endswith("."):
        errors.append("neteisingas_email")
        return


    # local, domain = email.split("@")
    # if local == "" or domain == "" or "." not in domain or domain.startswith(".") or domain.endswith("."):
    #     errors.append("neteisingas_email")

    # local – prieš @    ---   domain – po @
    local, domain = email.split("@")
    if local == "" or domain == "":
        errors.append("neteisingas_email")
        return
    #be tasko po @ – neteisingas email
    if "." not in domain or domain.startswith(".") or domain.endswith("."):
        errors.append("neteisingas_email")


def validate_password(pw, errors):
    #Jei slaptazodis tuscias - netikrinam, nes tuscias klaida jau prideda validate_required kaip tuscias_slaptazodis
    #Kad nebutu 2 klaidos vienu metu (tuscias_slaptazodis ir silpnas_slaptazodis)
    if is_blank(pw):
        return
    #paverciam i string, kad len(pw) ir for ch in pw  veiktu
    pw = str(pw)

    ##netinka per trumpas ir tarpai
    if len(pw) < 10 or " " in pw:
        errors.append("silpnas_slaptazodis")
        return

    # ok = all(
    #     [
    #         any(ch.isupper() for ch in pw),
    #         any(ch.islower() for ch in pw),
    #         any(ch.isdigit() for ch in pw),
    #         any(ch in SPECIAL for ch in pw),
    #     ]
    # )


    #GENERATOR expression - ar simbolis yra didzioji raide
    #all() grazina TRUE -  JEI VISOS salygos teisingos
    ok = all((
        #JEI randa bent 1 — any(...) GRAZINA TRUE
        any(ch.isupper() for ch in pw), #arDidzioji
        any(ch.islower() for ch in pw), #arMazoji
        any(ch.isdigit() for ch in pw), #arSkaicius
        any(ch in SPECIAL for ch in pw), #ar yra bent 1 simbolis slaptazod, kuris priklauso SPECIAL aibei
    ))

    if not ok:
        errors.append("silpnas_slaptazodis")


def validate_age(age_str, errors):
    if is_blank(age_str):
        return
    try:
        #konvertuojam i INT nes CSV grazina kaip teksta ir negalima palyginti < 18
        age = int(str(age_str).strip())
    #gaudo klaidas - ValueError, TypeError irgi
    #nesvarbu kokia klaida - svarbu: amžius netink > pridek klaida ir sustok
    except Exception:
        errors.append("neteisingas_amzius")
        return

    if age < 13 or age > 100:
        errors.append("neteisingas_amzius")
        return
    #atskira klaida, net jei amzius siaip galiojantis
    if age < 18:
        errors.append("nepilnametis")




def validate_phone(phone, errors):
    #telefonas papildomas – jei visai nera, ne klaida
    p = "" if phone is None else str(phone).strip()
    if p == "":
        return
    #su tarpais netink nr
    if " " in p:
        errors.append("neteisingas_telefonas")
        return

    # if p.startswith("+"):
    #     digits = p[1:]
    #     if not digits.isdigit():
    #         errors.append("neteisingas_telefonas")
    #         return

    #     # +370XXXXXXXX (12 simbolių)
    #     if p.startswith("+370") and len(p) == 12:
    #         return

    #     errors.append("neteisingas_telefonas")
    #     return

    if p.startswith("+"):
        if not p[1:].isdigit():
            errors.append("neteisingas_telefonas")
            return
        if p.startswith("+370") and len(p) == 12:
            return
        errors.append("neteisingas_telefonas")
        return

    if not p.isdigit():
        errors.append("neteisingas_telefonas")
        return

    # 06XXXXXXXX (9) – TINKAMAS
    if len(p) == 9 and p.startswith("06"):
        return

    # 86XXXXXXXX (9) – NETINKAMAS
    if len(p) == 9 and p.startswith("86"):
        errors.append("neteisingas_telefonas")
        return

    errors.append("neteisingas_telefonas")


# miestas nebtinas, BET jei empty / per trumpas - rodom klaida
# def validate_city(city, errors):
#     city = "" if city is None else str(city)
#     if city.strip() == "" or len(city.strip()) < 2:
#         errors.append("truksta_miesto")


def validate_city(city, errors):
    #ternary operator - jei city yra None > negali daryti city.strip() > TDL None paverciam i "" ir strip nuima tarpus
    c = "" if city is None else str(city).strip()
    #jei neirasytas / arba per trumpas
    if c == "" or len(c) < 2:
        errors.append("truksta_miesto")

def validate_record(rec):
    errors = [] #klaidu masyvas
    validate_required(rec, errors)
    validate_email(rec.get("email", ""), errors)
    validate_password(rec.get("slaptazodis", ""), errors)
    validate_age(rec.get("amzius", ""), errors)
    validate_phone(rec.get("telefonas", ""), errors)
    validate_city(rec.get("miestas", ""), errors)
    return errors


def apply_duplicates(rows):
    # A) grieztas dublikatas pagal email
    seen = set()
    for rec in rows:
        email = str(rec.get("email", "")).strip()
        if is_blank(email):
            continue
        #pirmas email - OK - visi kiti - dublikatas_email
        if email in seen:
            rec["klaidos"].append("dublikatas_email")
        else:
            seen.add(email)

    # B) minkstas pasikartojantis vardas (jei kartojasi >= 2 kartus)
    #kiek kart pasikartoja vardai
    name_counts = collections.Counter(
        str(r.get("vardas", "")).strip() for r in rows if not is_blank(r.get("vardas", ""))
    )
    for rec in rows:
        name = str(rec.get("vardas", "")).strip()
        if not is_blank(name) and name_counts[name] >= 2:
            rec["klaidos"].append("pasikartojantis_vardas")


def build_report(rows):
    total = len(rows)
    correct = sum(1 for r in rows if len(r["klaidos"]) == 0)
    with_errors = total - correct
    dup_emails = sum(1 for r in rows if "dublikatas_email" in r["klaidos"])

    err_counter = collections.Counter()
    for r in rows:
        err_counter.update(r["klaidos"])
    #suskaiciuoja visas klaidas - returnina TOP 3
    top3 = err_counter.most_common(3)

    out = []
    out.append("REGISTRACIJŲ VALIDAVIMO ATASKAITA")
    out.append("=" * 36)
    out.append("")
    out.append("=== SANTRAUKA ===")
    out.append(f"Nuskaityta įrašų: {total}")
    out.append(f"Teisingi įrašai: {correct}")
    out.append(f"Įrašai su klaidomis: {with_errors}")
    out.append(f"Dublikatai pagal email: {dup_emails}")
    out.append("")
    out.append("TOP 3 dažniausios klaidos:")
    for i, (err, cnt) in enumerate(top3, start=1):
        out.append(f"{i}) {err} ({cnt})")

    out.append("")
    out.append("-" * 36)
    out.append("")
    out.append("=== DETALĖS ===")
    out.append("")

    for r in rows:
        #teisingu irasu detaliu nespausdinam
        if not r["klaidos"]:
            continue

        name = str(r.get("vardas", "")).strip()
        email = str(r.get("email", "")).strip()
        show_name = name if not is_blank(name) else "(trūksta vardo)"
        show_email = email if not is_blank(email) else "(trūksta email)"

        out.append(f"[{r['eilute']}] {show_name} <{show_email}>")
        out.append("Klaidos: " + ", ".join(r["klaidos"]))
        out.append("")

    out.append("-" * 36)
    out.append("")
    out.append("Ataskaita sugeneruota: " + datetime.date.today().isoformat())

    return "\n".join(out)


def main():
    #sys.argv - sarasas ka parasai i terminala (python script.py > sys.argv = ["script.py"])
    #python script.py mano.csv rezultatas.txt > sys.argv[0]="script.py" | sys.argv[1]="mano.csv"
    #len(sys.argv) > 1 - kad nepaimtume neegzistuojancio elemento ir negautume IndexError
    in_path = sys.argv[1] if len(sys.argv) > 1 else "registracija.csv"
    out_path = sys.argv[2] if len(sys.argv) > 2 else "ataskaita.txt"

    rows, enc = read_csv_rows(in_path)
    for r in rows: #nuskaito rows
        r["klaidos"] = validate_record(r) #kiekvienam row randa klaidas > ideda i r["klaidos"]

    apply_duplicates(rows) #tikrina dublicatus varda+email

    report = build_report(rows) #suformuoja report ir > iraso i TXT faila
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"OK: {out_path} (CSV encoding: {enc})")

#JEI failas paleistas tiesiogiai >vykdom main() --- jei importuotas > ne
if __name__ == "__main__":
    main()