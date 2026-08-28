#!/usr/bin/env python3
"""
prospectar.py — Gera dossiê de prospecção para uma empresa-alvo.

Uso:
    python3 prospectar.py "Nome da Empresa" [--cidade "Cidade/UF"]
    python3 prospectar.py "Nome da Empresa" [--dominio site.com.br]

Fluxo:
  1. web_search por site + contato + CNPJ
  2. Extrai site oficial e página de contato
  3. Detecta fingerprint básico do site (WordPress? responsivo? portais?)
  4. Salva dossiê em ~/prospeccao/dossies/<slug>.md
  5. Adiciona/atualiza linha no pipeline.csv

Depois: o Hermes completa o dossiê (decisores no LinkedIn, fingerprint do
portal via browser, teste de APIs) e gera as 3 mensagens.
"""
import sys, os, re, csv, json, argparse, datetime, urllib.request, urllib.parse

# web_search só existe no ambiente execute_code do Hermes; fallback standalone via DDG HTML
try:
    from hermes_tools import web_search, web_extract
except ImportError:
    web_search = None
    web_extract = None


def ddg_search(query, limit=5):
    """Busca simples via DuckDuckGo HTML (sem API key). Retorna lista de dicts."""
    url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(query)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; HermesProspect/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            html = r.read().decode("utf-8", errors="replace")
    except Exception as e:
        return [{"error": str(e)}]
    results = []
    for m in re.finditer(r'class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        href = m.group(1)
        title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if "uddg=" in href:
            href = urllib.parse.unquote(re.search(r"uddg=([^&]+)", href).group(1))
        results.append({"url": href, "title": title, "description": ""})
        if len(results) >= limit:
            break
    return results


def do_search(query, limit=5):
    """Usa hermes_tools se disponível, senão DDG HTML."""
    if web_search is not None:
        try:
            r = web_search(query, limit=limit)
            return r.get("data", {}).get("web", [])
        except Exception:
            pass
    return ddg_search(query, limit)

PROSPECCAO = os.path.expanduser("~/prospeccao")
DOSSIES = os.path.join(PROSPECCAO, "dossies")
PIPELINE = os.path.join(PROSPECCAO, "pipeline.csv")
TEMPLATE = os.path.join(DOSSIES, "TEMPLATE.md")

# Schema canônico (ver atualizar_pipeline.py / adicionar_leads.py).
# Novas colunas de estado estruturado são append-only, defaults vazios.
FULL_COLUMNS = [
    "id", "empresa", "dominio", "setor", "cidade", "contato_principal",
    "cargo", "canal", "status", "data_prospeccao", "dossie_path",
    "observacoes", "score_quente",
    "product", "fit", "intent", "persona", "authority", "pain",
    "pain_confirmed", "pain_confidence", "impact", "impact_confidence",
    "urgency", "current_solution", "technical_constraints", "budget_signal",
    "interest", "objection_type", "objection_detail", "loss_reason",
    "next_action", "next_action_reason", "last_interaction",
]

SLUG_RE = re.compile(r"[^a-z0-9]+")


def slugify(name):
    return SLUG_RE.sub("-", name.lower()).strip("-")


def first_int(s):
    nums = re.findall(r"\d{5,}", s)
    return nums[0] if nums else ""


def fetch_headers(url, timeout=15):
    """Pega status + headers de um URL (para fingerprint rápido)."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; HermesProspect/1.0)"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            headers = dict(r.headers)
            body = r.read(200000).decode("utf-8", errors="replace")
            return r.status, headers, body
    except Exception as e:
        return None, {}, str(e)


def fingerprint_site(domain):
    """Detecta stack básica do site institucional."""
    url = f"https://{domain}" if not domain.startswith("http") else domain
    status, headers, body = fetch_headers(url)
    result = {"url": url, "status": status}
    if not body:
        result["error"] = str(body) if isinstance(body, str) else "sem corpo"
        return result

    low = body.lower()
    result["generator"] = re.search(r'<meta name="generator"[^>]*content="([^"]*)"', body, re.I)
    result["generator"] = result["generator"].group(1) if result["generator"] else "n/a"
    result["wordpress"] = "wp-content" in low or "wp-includes" in low
    result["viewsport"] = 'name="viewport"' in low
    result["jquery"] = "jquery" in low
    result["tables"] = low.count("<table")
    result["title"] = re.search(r"<title>([^<]*)</title>", body, re.I).group(1).strip()[:120] if re.search(r"<title>([^<]*)</title>", body, re.I) else ""
    result["portals"] = re.findall(r'href="([^"]*(?:portal|areadocliente|area-do-cliente|cliente|login)[^"]*)"', body, re.I)[:10]
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("empresa")
    ap.add_argument("--cidade", default="")
    ap.add_argument("--dominio", default="")
    ap.add_argument("--skip-web", action="store_true", help="pula web_search (usa só dominio)")
    args = ap.parse_args()

    nome = args.empresa
    slug = slugify(nome)
    print(f"🔍 Prospecção: {nome}")

    # 1. Web search por site/contato/CNPJ
    dados = {"empresa": nome, "dominio": args.dominio, "cidade": args.cidade}
    if not args.skip_web:
        queries = [f'"{nome}" contato', f'"{nome}" CNPJ']
        if args.cidade:
            queries.insert(0, f'"{nome}" "{args.cidade}"')
        resultados = []
        for q in queries:
            try:
                r = do_search(q, limit=5)
                resultados.extend(r)
            except Exception as e:
                print(f"  ⚠️ busca({q!r}) falhou: {e}")
        # domínio provável
        if not dados["dominio"]:
            for item in resultados:
                u = item.get("url", "")
                m = re.match(r"https?://(?:www\.)?([^/]+)", u)
                if m:
                    d = m.group(1)
                    if nome.lower().replace(" ", "") in d.replace("www.", "").replace(".com.br", "").replace(".com", ""):
                        dados["dominio"] = d
                        break
        print(f"  🌐 domínio detectado: {dados['dominio'] or 'não detectado (passar --dominio)'}")

    # 2. Fingerprint do site institucional
    if dados["dominio"]:
        fp = fingerprint_site(dados["dominio"])
        print(f"  🏗️  site: {fp.get('title','')[:60]} | status {fp.get('status')} | WordPress: {fp.get('wordpress')} | viewport: {fp.get('viewsport')} | tables: {fp.get('tables')}")
    else:
        fp = {}

    # 3. Monta dossiê a partir do template
    with open(TEMPLATE) as f:
        dossie = f.read()
    hoje = datetime.date.today().isoformat()
    subs = {
        "[EMPRESA]": nome,
        "[nome]": nome,
        "[DATA]": hoje,
        "[MAPEADO | EMPRESA PESQUISADA | CONTATO | ENGAJADO | DISCOVERY | QUALIFICADO | DEMO | PROPOSTA_ENVIADA | NEGOCIACAO | GANHO | PERDIDO]": "MAPEADO",
        "[site]": dados["dominio"] or "?",
        "[ex: Loteadora/Incorporadora]": "?",
        "[cidade]": dados["cidade"] or "?",
        "[cnpj]": "?",
        "[funcionários, se disponível]": "?",
        "[contato@]": "?",
        "[(XX) XXXX-XXXX]": "?",
        "[(XX) 9 XXXX-XXXX]": "?",
    }
    # fingerprint
    if fp:
        plataforma = "WordPress" if fp.get("wordpress") else (fp.get("generator") or "Desconhecida")
        responsivo = "sim" if fp.get("viewsport") else "não (sem viewport meta)"
        subs["[WordPress | HTML | outro]"] = plataforma
        subs["[sim | não | parcial]"] = responsivo
    for k, v in subs.items():
        dossie = dossie.replace(k, v)

    path = os.path.join(DOSSIES, f"{slug}.md")
    with open(path, "w") as f:
        f.write(dossie)
    print(f"  📄 dossiê salvo: {path}")

    # 4. Pipeline CSV (upsert por empresa — evita duplicados)
    row = {
        "id": slug.upper(),
        "empresa": nome,
        "dominio": dados["dominio"] or "",
        "setor": "?",
        "cidade": dados["cidade"],
        "contato_principal": "",
        "cargo": "",
        "canal": "",
        "status": "mapeado",
        "data_prospeccao": hoje,
        "dossie_path": path,
        "observacoes": "",
        # estado estruturado (Sales Decision Engine) — defaults vazios
        "product": "", "fit": "", "intent": "", "persona": "", "authority": "",
        "pain": "", "pain_confirmed": "", "pain_confidence": "", "impact": "",
        "impact_confidence": "", "urgency": "", "current_solution": "",
        "technical_constraints": "", "budget_signal": "", "interest": "",
        "objection_type": "", "objection_detail": "", "loss_reason": "",
        "next_action": "", "next_action_reason": "", "last_interaction": "",
    }
    row = {c: (row.get(c) or "") for c in FULL_COLUMNS}
    linhas = []
    if os.path.exists(PIPELINE):
        with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
            linhas = list(csv.DictReader(f))
    existe = False
    for i, l in enumerate(linhas):
        if l.get("empresa", "").strip().lower() == nome.lower():
            l = {c: (l.get(c) or "") for c in FULL_COLUMNS}
            # atualiza só campos vazios/recém-conhecidos
            for k in row:
                if not l.get(k) and row[k]:
                    l[k] = row[k]
            linhas[i] = l
            existe = True
            break
    if not existe:
        linhas.append(row)
    linhas = [{c: (r.get(c) or "") for c in FULL_COLUMNS} for r in linhas]
    with open(PIPELINE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FULL_COLUMNS)
        w.writeheader()
        w.writerows(linhas)
    print(f"  📊 pipeline atualizado ({'atualizado' if existe else 'adicionado'}): {PIPELINE}")
    print("\n✅ Próximo passo: peça pro Hermes completar o dossiê (LinkedIn + fingerprint do portal + teste de API) e gerar as 3 mensagens.")


if __name__ == "__main__":
    main()
