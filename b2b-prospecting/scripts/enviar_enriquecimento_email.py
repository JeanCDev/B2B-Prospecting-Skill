#!/usr/bin/env python3
"""
enviar_enriquecimento_email.py — Gera e envia e-mail de enriquecimento de leads.

Padrao: monta HTML (claro, B2B, gradiente Twogether) com 1 card por empresa
enriquecida e envia via ~/.hermes/scripts/send_email.py (identidade hermes@).

Uso:
  # Preview (vai pra jeangames15@gmail.com, nao dispara pro cliente):
  python3 enviar_enriquecimento_email.py --ids CONTJET WEBGROUP-CONT ...

  # Enviar de verdade (mesmo destino, sem preview):
  python3 enviar_enriquecimento_email.py --ids CONTJET WEBGROUP-CONT ... --enviar

  # Pegar todas as linhas 'mapeado' do pipeline que foram atualizadas hoje:
  python3 enviar_enriquecimento_email.py --auto-hoje

Regra da skill b2b-prospecting: SEMPRE rodar em preview antes do disparo real.
O e-mail e' de automacao interna (hermes@), destino padrao = jeangames15@gmail.com.
"""
import os, re, argparse, subprocess, csv, datetime

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
PROSPECCAO = os.path.expanduser("~/prospeccao")
DOSSIE_DIR = os.path.join(PROSPECCAO, "dossies")
PIPELINE = os.path.join(PROSPECCAO, "pipeline.csv")
SEND_EMAIL = os.path.expanduser("~/.hermes/scripts/send_email.py")
EMAILS_DIR = os.path.join(PROSPECCAO, "emails")
DESTINO = "jeangames15@gmail.com"
HOJE = datetime.date.today().strftime("%d/%m/%Y")


def ler_dossie(caminho, eid=None):
    """Le o dossie e extrai campos. TOLERANTE a dois formatos de dossie:
    (A) estilo legado com emoji nos cabecalhos (## 2️⃣ Decisores) e campos
        **Razão social:** / **CNPJ:** / **Site:** / **Cidade:** · ...
    (B) estilo do template oficial da skill (## 2. Decisores em tabela, sem
        campo Razão social/CNPJ explicito). Nesse caso, os dados de identidade
        sao recuperados do pipeline.csv (fallback) e as secoes por numero.
    """
    txt = open(caminho, encoding="utf-8").read()
    d = {}

    # --- Campos de identidade: tenta no dossie, cai no pipeline.csv ---
    def _busca(pat):
        m = re.search(pat, txt)
        return m.group(1).strip() if m else None

    razao = _busca(r"\*\*Razão social:\*\*\s*(.+)")
    cnpj = _busca(r"\*\*CNPJ:\*\*\s*(.+)")
    site = _busca(r"\*\*Site:\*\*\s*(https?://\S+)")
    cidade = _busca(r"\*\*Cidade:\*\*\s*(.+?)\s*·")

    # fallback no pipeline.csv (colunas empresa/dominio/cidade/observacoes)
    pipe = {}
    if eid:
        try:
            with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    if r.get("id", "").strip() == eid:
                        pipe = r
                        break
        except Exception:
            pass

    d["razao"] = razao or pipe.get("empresa", "").strip() or ""
    d["cnpj"] = cnpj or "NÃO LOCALIZADO"
    d["site"] = site or ("https://" + pipe.get("dominio", "").strip()) if pipe.get("dominio") else ""
    d["cidade"] = cidade or pipe.get("cidade", "").strip() or ""

    # --- Seções: aceita tanto '## 2️⃣' quanto '## 2.' (ponto) ---
    def _secao(nome_emoji, nome_pt):
        # tenta emoji primeiro, depois ponto
        for ini in (nome_emoji, nome_pt):
            # acha o ini e captura ate o proximo '## ' ou fim
            m = re.search(re.escape(ini) + r".*?(?=\n## |\Z)", txt, re.S)
            if m:
                return m.group(0).strip()
        return ""

    d["decisores"] = _secao(r"## 2️⃣ Decisores", r"## 2\. Decisores")
    d["canais"] = _secao(r"## 3️⃣ Canais oficiais", r"## 3\. Canais oficiais")
    d["obs"] = _secao(r"## 8️⃣ Observações", r"## 8\. Observações")
    # se nao achou observacoes numeradas, usa a secao generica 'Observações'
    if not d["obs"]:
        m = re.search(r"## Observações.*?(?=\n## |\Z)", txt, re.S)
        d["obs"] = m.group(0).strip() if m else ""

    # protege contra campos None
    for k in d:
        if d[k] is None:
            d[k] = ""
    return d


def md_para_html(md):
    out = []
    for ln in md.split("\n"):
        ln = ln.strip()
        if not ln:
            continue
        ln = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", ln)
        ln = re.sub(r"✉️\s*(\S+@\S+)", r"✉️ <a href='mailto:\1'>\1</a>", ln)
        ln = re.sub(r"🌐\s*(https?://\S+)", r"🌐 <a href='\1'>\1</a>", ln)
        # E-mail de enriquecimento é ENTREGA INTERNA pro Jean (resumo de dados).
        # NÃO tem CTA: o WhatsApp do prospect aparece como TEXTO PURO, sem link.
        # Remove qualquer wa.me que por acaso venha do dossiê (deixa só o número como texto).
        ln = re.sub(r"💬\s*WhatsApp:\s*https?://wa\.me/(\d+)",
                    r"💬 WhatsApp: (\1)", ln)
        ln = re.sub(r"https?://wa\.me/\d+", "(ver WhatsApp acima)", ln)
        # (O prospect é quem recebe CTA apontando pro Jean — não este e-mail.)
        out.append(f"<div style='margin:2px 0;'>{ln}</div>")
    return "\n".join(out)


def montar_html(empresas):
    cards = []
    for i, (eid, d) in enumerate(empresas, 1):
        cards.append(f"""
    <div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:10px;padding:18px 20px;margin-bottom:14px;">
      <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
        <div style="background:#1a5b8f;color:#fff;font-weight:700;border-radius:6px;width:28px;height:28px;display:flex;align-items:center;justify-content:center;font-size:14px;">{i}</div>
        <div style="font-size:17px;font-weight:700;color:#1a365d;">{eid.replace('-', ' ').title()}</div>
      </div>
      <div style="font-size:13px;color:#4a5568;margin-bottom:10px;">
        <b>Razão social:</b> {d['razao']}<br>
        <b>CNPJ:</b> {d['cnpj']} · <b>Cidade:</b> {d['cidade']}
      </div>
      <div style="font-size:13px;color:#2d3748;line-height:1.5;">
        {md_para_html(d['decisores'])}
        {md_para_html(d['canais'])}
      </div>
      <div style="font-size:13px;color:#2d3748;line-height:1.5;margin-top:8px;border-top:1px dashed #e2e8f0;padding-top:8px;">
        {md_para_html(d['obs'])}
      </div>
    </div>""")
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
<body style="margin:0;padding:0;background:#f4f6f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;">
  <div style="max-width:680px;margin:0 auto;padding:24px 12px;">
    <div style="background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,0.08);">
      <div style="background:linear-gradient(135deg,#0e3a5f 0%,#1a5b8f 100%);padding:32px;color:#ffffff;text-align:center;">
        <div style="font-size:13px;letter-spacing:2px;text-transform:uppercase;opacity:0.85;margin-bottom:8px;">Twogether</div>
        <div style="font-size:24px;font-weight:700;margin-bottom:6px;">Enriquecimento de Leads</div>
        <div style="font-size:15px;opacity:0.9;">{len(empresas)} empresas mapeadas · {HOJE}</div>
      </div>
      <div style="padding:28px 24px;">
        <p style="font-size:14px;color:#2d3748;margin:0 0 18px;">Olá! Aqui é o <strong>Hermes</strong>, assistente do <strong>Jean Gomes</strong> da Twogether 👋<br>
        Enriqueci os dados das empresas abaixo. Dossiês completos em <code>~/prospeccao/dossies/</code>.</p>
        {''.join(cards)}
      </div>
      <div style="background:#f8fafc;border-top:1px solid #e2e8f0;padding:24px 32px;">
        <div style="font-size:16px;font-weight:700;color:#1a5b8f;">Jean Gomes</div>
        <div style="font-size:14px;color:#4a5568;margin-bottom:10px;">Senior Software Engineer · Twogether</div>
        <div style="font-size:14px;color:#4a5568;line-height:1.8;">📱 (47) 98495-2690<br>✉️ jean@twogetherapp.cloud</div>
      </div>
    </div>
    <div style="text-align:center;margin-top:16px;font-size:12px;color:#a0aec0;">Enviado por Hermes do Twogether · hermes@twogetherapp.cloud</div>
  </div>
</body></html>"""


def ids_auto_hoje():
    hoje_iso = datetime.date.today().strftime("%Y-%m-%d")
    ids = []
    with open(PIPELINE, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("status", "").strip().lower() == "mapeado" and \
               row.get("data_prospeccao", "").strip() == hoje_iso:
                ids.append(row["id"].strip())
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="+", help="IDs no pipeline (ex.: CONTJET WEBGROUP-CONT)")
    ap.add_argument("--auto-hoje", action="store_true", help="pega todos os 'mapeado' com data de hoje")
    ap.add_argument("--enviar", action="store_true", help="dispara de verdade (sem preview)")
    ap.add_argument("--assunto", default=None)
    a = ap.parse_args()

    if a.auto_hoje:
        ids = ids_auto_hoje()
    elif a.ids:
        ids = a.ids
    else:
        ap.error("Informe --ids ou --auto-hoje")

    if not ids:
        print("⚠️ Nenhum lead para enviar.")
        return

    empresas = []
    for eid in ids:
        # procura o arquivo de dossie correspondente
        candidatos = [f for f in os.listdir(DOSSIE_DIR)
                      if f.endswith(".md") and f != "TEMPLATE.md"
                      and eid.split("-")[0].lower() in f.lower()]
        if not candidatos:
            print(f"⚠️ Dossiê não encontrado para {eid}, pulando.")
            continue
        d = ler_dossie(os.path.join(DOSSIE_DIR, candidatos[0]), eid=eid)
        empresas.append((eid, d))

    if not empresas:
        print("⚠️ Nenhum dossiê encontrado.")
        return

    html = montar_html(empresas)
    os.makedirs(EMAILS_DIR, exist_ok=True)
    out = os.path.join(EMAILS_DIR, f"enriquecimento-{datetime.date.today().strftime('%Y-%m-%d')}.html")
    open(out, "w", encoding="utf-8").write(html)
    print(f"✅ HTML gerado: {out} ({len(empresas)} empresas)")

    assunto = a.assunto or f"📊 Enriquecimento de Leads — {len(empresas)} empresas ({HOJE})"
    cmd = ["python3", SEND_EMAIL, "--from", "hermes", "--para", DESTINO,
           "--assunto", assunto, "--html", out]
    if not a.enviar:
        cmd += ["--preview-destino", DESTINO]
    print("📤 Enviando (preview)" if not a.enviar else "📤 Enviando (real)")
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
