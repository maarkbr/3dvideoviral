#!/usr/bin/env python3
"""Fase 2 — Descoberta. Busca empresas no Google Places API (New), verifica site e pontua.
Uso: python3 scripts/descobrir.py "barbearia" "Vitória da Conquista, BA" [paginas=3]
Chave: header X-Goog-Api-Key (injetado pelo proxy do ambiente; localmente use GOOGLE_PLACES_KEY)."""
import json, os, sys, time, re, csv, datetime, urllib.request

CAMPOS = ",".join("places."+c for c in [
    "id","displayName","formattedAddress","nationalPhoneNumber","internationalPhoneNumber",
    "websiteUri","rating","userRatingCount","businessStatus","googleMapsUri","primaryType",
    "primaryTypeDisplayName","regularOpeningHours.weekdayDescriptions"]) + ",nextPageToken"

def buscar(q, token=None):
    body = {"textQuery": q, "languageCode": "pt-BR", "regionCode": "BR", "pageSize": 20}
    if token: body["pageToken"] = token
    req = urllib.request.Request("https://places.googleapis.com/v1/places:searchText",
        data=json.dumps(body).encode(), method="POST", headers={
        "Content-Type": "application/json", "X-Goog-FieldMask": CAMPOS,
        "X-Goog-Api-Key": os.environ.get("GOOGLE_PLACES_KEY", "injetado-pelo-proxy")})
    return json.load(urllib.request.urlopen(req, timeout=30))

REDE_SOCIAL = re.compile(r"instagram\.com|facebook\.com|linktr\.ee|wa\.me|whatsapp|beacons\.ai|linkbio|bio\.site", re.I)
SEGMENTO = {  # potencial comercial do segmento (0-15) — revisar com dados reais
 "barbearia":13,"salão":12,"estética":15,"clínica":15,"dentista":15,"odontologia":15,"fisioterapia":14,
 "pet":12,"veterinária":14,"academia":12,"pilates":13,"oficina":11,"restaurante":10,"hamburgueria":9,
 "pizzaria":9,"pousada":15,"hotel":15,"advocacia":14,"contabilidade":13,"imobiliária":14,"psicólogo":13}

def pontuar(p, nicho):
    s, ev = {}, []
    site = p.get("websiteUri", "")
    if not site: s["site"] = 25; ev.append("Google sem site cadastrado (confirmar busca manual)")
    elif REDE_SOCIAL.search(site): s["site"] = 20; ev.append(f"'site' do Google é rede social: {site}")
    else: s["site"] = 0; ev.append(f"tem site: {site}")
    r, n = p.get("rating", 0), p.get("userRatingCount", 0)
    s["reputacao"] = (12 if r >= 4.7 else 9 if r >= 4.5 else 5 if r >= 4.2 else 0) + (8 if n >= 100 else 6 if n >= 50 else 4 if n >= 20 else 1 if n else 0)
    s["segmento"] = next((v for k, v in SEGMENTO.items() if k in nicho.lower()), 10)
    s["atividade"] = (0 if p.get("businessStatus") != "OPERATIONAL" else 7) + (8 if n >= 100 else 5 if n >= 40 else 2)
    tel = re.sub(r"\D", "", p.get("nationalPhoneNumber", ""))
    s["contato"] = 10 if len(tel) == 11 and tel[2] == "9" else 5 if tel else 0  # celular => provável WhatsApp
    s["oportunidade"] = 5   # provisório: definido na Fase 3 (pesquisa individual)
    s["info"] = min(5, sum(bool(p.get(k)) for k in ["formattedAddress","nationalPhoneNumber","regularOpeningHours","rating","primaryType"]))
    return sum(s.values()), s, ev

def main():
    nicho, cidade = sys.argv[1], sys.argv[2]; pags = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    tok, todos = None, []
    for _ in range(pags):
        d = buscar(f"{nicho} em {cidade}", tok); todos += d.get("places", [])
        tok = d.get("nextPageToken")
        if not tok: break
        time.sleep(2)
    hoje = datetime.date.today().isoformat()
    os.makedirs("dados", exist_ok=True)
    json.dump(todos, open(f"dados/bruto-{nicho}-{hoje}.json", "w"), ensure_ascii=False, indent=1)
    linhas = []
    for p in todos:
        tot, s, ev = pontuar(p, nicho)
        linhas.append({"data": hoje, "place_id": p["id"], "nome": p["displayName"]["text"], "nicho": nicho,
            "cidade": cidade, "endereco": p.get("formattedAddress",""), "telefone": p.get("nationalPhoneNumber",""),
            "site_google": p.get("websiteUri",""), "nota": p.get("rating",""), "avaliacoes": p.get("userRatingCount",0),
            "maps": p.get("googleMapsUri",""), "score_inicial": tot, "detalhe_score": json.dumps(s), "evidencias": " | ".join(ev),
            "etapa": "Descartado-tem site" if s["site"] == 0 else "1-Descoberto" if tot < 50 else "2-Em investigação"})
    linhas.sort(key=lambda x: -x["score_inicial"])
    arq = "crm.csv"; novo = not os.path.exists(arq)
    vistos = set() if novo else {r["place_id"] for r in csv.DictReader(open(arq))}
    with open(arq, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()) + ["decisor","instagram","pesquisa","oportunidade","link_demo","historico","objecoes","proxima_acao","motivo_perda"] if linhas else [])
        if novo and linhas: w.writeheader()
        for l in linhas:
            if l["place_id"] not in vistos: w.writerow(l)
    for l in linhas[:15]:
        print(f'{l["score_inicial"]:>3}  {l["nota"]}★ ({l["avaliacoes"]})  {l["nome"]}  | {l["telefone"]} | {l["evidencias"]}')
    print(f"\n{len(linhas)} empresas; {sum(not l['site_google'] for l in linhas)} sem site no Google.")

if __name__ == "__main__": main()
