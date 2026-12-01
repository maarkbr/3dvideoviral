#!/usr/bin/env python3
"""Importa o CSV/XLSX exportado pela extensão 'Maps Scraper & Leads Extractor' (ou similar),
normaliza colunas, pontua com os mesmos critérios do descobrir.py e grava no crm.csv.
Uso: python3 scripts/importar.py arquivo.csv "barbearia" "Vitória da Conquista, BA" """
import csv, sys, os, json, re, datetime, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from descobrir import pontuar

ALIAS = {  # nome normalizado -> possíveis cabeçalhos da extensão
 "nome": ["name","title","nome","business name","empresa"],
 "nota": ["rating","stars","nota","avaliação","total score","totalscore"],
 "avaliacoes": ["reviews","reviews count","reviewscount","review count","avaliações","number of reviews","total reviews"],
 "telefone": ["phone","phone number","telefone","phones","contact"],
 "site": ["website","site","web","url do site","domain"],
 "endereco": ["address","full address","endereço","street"],
 "categoria": ["category","categories","categoria","type","main category"],
 "maps": ["url","google maps url","maps url","link","place url","googlemapsurl"],
 "instagram": ["instagram"], "email": ["email","emails","e-mail"],
 "horario": ["opening hours","hours","horário","workday timing"],
 "status": ["status","business status","closed"],
}

def ler(arq):
    if arq.lower().endswith((".xlsx",".xls")):
        import openpyxl
        ws = openpyxl.load_workbook(arq, read_only=True).active
        rows = list(ws.values); cab = [str(c or "").strip() for c in rows[0]]
        return [dict(zip(cab, r)) for r in rows[1:]]
    txt = open(arq, encoding="utf-8-sig", errors="replace").read()
    dialeto = csv.Sniffer().sniff(txt[:5000], delimiters=",;\t")
    return list(csv.DictReader(txt.splitlines(), dialect=dialeto))

def num(v):
    m = re.search(r"\d+(?:[.,]\d+)?", str(v or "")); return float(m.group().replace(",", ".")) if m else 0

def main():
    arq, nicho, cidade = sys.argv[1], sys.argv[2], sys.argv[3]
    linhas = ler(arq)
    if not linhas: sys.exit("arquivo vazio")
    mapa = {}
    for k, als in ALIAS.items():
        for c in linhas[0]:
            if c and c.strip().lower() in als: mapa[k] = c; break
    print("colunas reconhecidas:", mapa)
    print("colunas ignoradas:", [c for c in linhas[0] if c not in mapa.values()])
    g = lambda r, k: str(r.get(mapa.get(k, ""), "") or "").strip()
    hoje = datetime.date.today().isoformat(); saida = []
    for r in linhas:
        nome = g(r, "nome")
        if not nome: continue
        tel = g(r, "telefone"); dig = re.sub(r"\D", "", tel)
        if dig.startswith("55") and len(dig) > 11: dig = dig[2:]
        fechado = re.search(r"fechad|closed", g(r, "status"), re.I)
        p = {"websiteUri": g(r, "site"), "rating": num(g(r, "nota")), "userRatingCount": int(num(g(r, "avaliacoes"))),
             "businessStatus": "CLOSED" if fechado else "OPERATIONAL", "nationalPhoneNumber": dig,
             "formattedAddress": g(r, "endereco"), "regularOpeningHours": g(r, "horario"), "primaryType": g(r, "categoria")}
        tot, s, ev = pontuar(p, nicho)
        pid = "x" + hashlib.md5((nome + g(r, "endereco")).encode()).hexdigest()[:12]
        saida.append({"data": hoje, "place_id": pid, "nome": nome, "nicho": nicho, "cidade": cidade,
            "endereco": p["formattedAddress"], "telefone": tel, "site_google": p["websiteUri"], "nota": p["rating"],
            "avaliacoes": p["userRatingCount"], "maps": g(r, "maps"), "score_inicial": tot, "detalhe_score": json.dumps(s),
            "evidencias": " | ".join(ev), "etapa": "Descartado-tem site" if s["site"] == 0 else "1-Descoberto" if tot < 50 else "2-Em investigação",
            "instagram": g(r, "instagram"), "email": g(r, "email"), "categoria": g(r, "categoria")})
    saida.sort(key=lambda x: -x["score_inicial"])
    extras = ["decisor","pesquisa","oportunidade","prioridade","link_demo","historico","objecoes","proxima_acao","motivo_perda"]
    campos = list(saida[0].keys()) + extras
    novo = not os.path.exists("crm.csv")
    vistos = set() if novo else {(r["nome"], r["endereco"]) for r in csv.DictReader(open("crm.csv"))}
    with open("crm.csv", "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        if novo: w.writeheader()
        n = 0
        for l in saida:
            if (l["nome"], l["endereco"]) not in vistos: w.writerow(l); n += 1
    print(f"\n{len(saida)} lidas, {n} novas no CRM. Sem site: {sum(not l['site_google'] for l in saida)}. Score ≥65: {sum(l['score_inicial']>=65 for l in saida)}\n")
    for l in saida[:20]:
        print(f'{l["score_inicial"]:>3}  {l["nota"]}★ ({l["avaliacoes"]})  {l["nome"]} | {l["telefone"]} | {l["evidencias"]}')

if __name__ == "__main__": main()
