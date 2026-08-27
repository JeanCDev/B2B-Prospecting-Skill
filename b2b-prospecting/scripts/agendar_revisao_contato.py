#!/usr/bin/env python3
"""
agendar_revisao_contato.py — Gera os lembretes de revisão/abordagem (padrão 13/08/2026).

Cria, em ~/.hermes/scripts/:
  - revisar_emails_contabilidade.sh   (lembrete GERAL de manhã: revisar os e-mails)
  - revisar_<slug>.sh                 (1 por empresa: revisar e-mail + canais + copiar mensagens)

E imprime o plano de agendamento (cronjob) para o AGENTE executar:
  - 1 geral às 09:00 BRT (12:00 UTC)
  - N por empresa espalhadas 13:30–15:30 BRT (16:30–18:30 UTC), ~11 min de intervalo

REGRA CRÍTICA (corrigida 13/08): o link wa.me nos revisar_*.sh aponta para o
NÚMERO DO PROSPECT — o Jean clica e abre a conversa com ELE no próprio zap.
NUNCA apontar para 5547984952690 (Jean) nesses scripts (ele abriria conversa consigo mesmo).

O e-mail de enriquecimento (enviar_enriquecimento_email.py) é entrega interna e NÃO tem
link nenhum (grep -c wa.me -> 0). Aqui só os lembretes de AÇÃO usam wa.me do prospect.

O cronjob NÃO é CLI: este script só escreve os .sh e imprime os comandos cronjob
para o agente rodar (a ferramenta cronjob é do agente, não chamável de dentro do script).

Uso:
  python3 agendar_revisao_contato.py --auto-hoje
  python3 agendar_revisao_contato.py --ids CONTJET WEBGROUP-CONT GRUPO-ESTEVES
"""
import os, re, csv, argparse, glob, datetime

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
PROSPECCAO = os.path.expanduser("~/prospeccao")
DOSSIE_DIR = os.path.join(PROSPECCAO, "dossies")
PIPELINE = os.path.join(PROSPECCAO, "pipeline.csv")
SCRIPTS = os.path.expanduser("~/.hermes/scripts")
HOJE = datetime.date.today().strftime("%d/%m/%Y")

WA_PROSPECT_RE = re.compile(r"wa\.me/(\d+)")
JEAN_WA = "5547984952690"


def ler_dossie(caminho):
    txt = open(caminho, encoding="utf-8").read()
    d = {}
    m = re.search(r"\*\*Cidade:\*\*\s*(.+?)\s*·", txt)
    d["cidade"] = m.group(1).strip() if m else ""
    wm = re.search(r"💬\s*WhatsApp:\s*\((\d+)\)\s*(\d[\d\-]+)", txt)
    if wm:
        d["wa"] = "55" + wm.group(1) + re.sub(r"\D", "", wm.group(2))
    else:
        wm2 = WA_PROSPECT_RE.search(txt)
        d["wa"] = wm2.group(1) if wm2 else ""
    me = re.search(r"✉️\s*([\w.\-]+@[\w.\-]+)", txt)
    d["email"] = me.group(1) if me else ""
    ml = re.search(r"\*\*LinkedIn Empresa\*\*\s*\|\s*(https://[^ |]+)", txt)
    d["li"] = ml.group(1) if ml else ""
    mi = re.search(r"\*\*Instagram\*\*\s*\|\s*(https://[^ |]+)", txt)
    d["ig"] = mi.group(1) if mi else ""
    mf = re.search(r"\*\*Facebook\*\*\s*\|\s*(https://[^ |]+)", txt)
    d["fb"] = mf.group(1) if mf else ""
    return d


def slug(eid):
    return re.sub(r"[^a-z0-9]+", "_", eid.lower()).strip("_")


def pegar_leads(ids=None):
    leads = []
    if ids:
        for eid in ids:
            p = os.path.join(DOSSIE_DIR, slug(eid) + ".md")
            if not os.path.exists(p):
                cand = [f for f in glob.glob(os.path.join(DOSSIE_DIR, "*.md"))
                        if eid.lower().replace("-", "") in os.path.basename(f).lower().replace("-", "")]
                p = cand[0] if cand else None
            if p and os.path.exists(p):
                leads.append((eid, ler_dossie(p)))
        return leads
    with open(PIPELINE, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("status") == "mapeado" and row.get("data_prospeccao") == HOJE:
                eid = row.get("id")
                p = os.path.join(DOSSIE_DIR, slug(eid) + ".md")
                if os.path.exists(p):
                    leads.append((eid, ler_dossie(p)))
    return leads


def gerar_script_geral():
    path = os.path.join(SCRIPTS, "revisar_emails_contabilidade.sh")
    conteudo = f"""#!/bin/bash
echo '📧 REVISÃO DE E-MAILS — Leads de Contabilidade ({HOJE})

Jean, antes de entrar em contato, revise os e-mails de proposta gerados (padrão b2b-prospecting, reunião SEM compromisso).

📁 Localização:
  ~/prospeccao/emails/email-*.html

✅ Ação: abrir, conferir texto/CTA, e se estiverem ok, mandar como jean@ (você decide o momento).
⚠️ NÃO foram enviados automaticamente — só após sua revisão.
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    os.chmod(path, 0o755)
    return path


def gerar_script_empresa(eid, d):
    s = slug(eid)
    path = os.path.join(SCRIPTS, f"revisar_{s}.sh")
    cidade = d.get("cidade", "")
    wa = d.get("wa", "")
    wa_link = f"https://wa.me/{wa}" if wa else ""
    canais = []
    if wa:
        canais.append(f"  📱 WhatsApp: ({wa[2:4]}) {wa[4:]}  →  {wa_link}")
    if d.get("email"):
        canais.append(f"  ✉️ E-mail: {d['email']}")
    if d.get("li"):
        canais.append(f"  💼 LinkedIn: {d['li']}")
    if d.get("ig"):
        canais.append(f"  📷 Instagram: {d['ig']}")
    if d.get("fb"):
        canais.append(f"  📘 Facebook: {d['fb']}")
    canais_txt = "\n".join(canais) if canais else "  (sem canais confirmados no dossiê)"
    conteudo = f"""#!/bin/bash
echo '📋 REVISÃO DE CONTATO — {eid.replace("-", " ")} ({cidade})

Jean, revisou o e-mail e os canais de contato dessa empresa? O objetivo é agendar uma conversa de 15 min SEM COMPROMISSO.

📨 E-mail pronto (revisar antes de enviar):
  ~/prospeccao/emails/email-{s}.html

💬 Mensagem WhatsApp (copy-paste):
  Olá, equipe {eid.replace("-", " ")}! Sou o Jean, da Twogether. Acompanho o crescimento de vocês em {cidade} e identifiquei uma oportunidade de automatizar o primeiro contato no WhatsApp — captando mais clientes sem retrabalho. Queria convidar para uma conversa rápida de 15 minutos, sem compromisso nenhum. Teriam esse tempinho esta semana?

🔗 LinkedIn (convite ≤200 chars, validado):
  Olá! Acompanho a {eid.replace("-", " ")} e tenho uma ideia de atendimento automático no WhatsApp que pode destravar mais clientes. Topa uma conversa rápida, sem compromisso?

📡 Canais disponíveis:
{canais_txt}

✅ Ação sugerida: revisar o e-mail → se ok, mandar como jean@ → conectar no LinkedIn / WhatsApp / Instagram.
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    os.chmod(path, 0o755)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auto-hoje", action="store_true")
    ap.add_argument("--ids", nargs="+")
    a = ap.parse_args()
    leads = pegar_leads(a.ids) if a.ids else (pegar_leads() if a.auto_hoje else [])
    if not leads:
        print("Nenhum lead para agendar (confira --auto-hoje ou --ids).")
        return

    gerar_script_geral()
    for eid, d in leads:
        gerar_script_empresa(eid, d)
    print(f"✅ {len(leads)+1} scripts criados em {SCRIPTS}")

    bad = []
    for sh in glob.glob(os.path.join(SCRIPTS, "revisar_*.sh")):
        if JEAN_WA in open(sh, encoding="utf-8").read():
            bad.append(os.path.basename(sh))
    if bad:
        print(f"❌ ERRO: estes scripts apontam pro número do Jean (devem ser do prospect): {bad}")
        return

    print("\n=== PLANO DE CRON (cole no agente / rode via ferramenta cronjob) ===")
    print("# Geral (manhã):")
    print(f'cronjob create --name "revisar-emails-{HOJE}" --schedule "{HOJE}T12:00:00" --script revisar_emails_contabilidade.sh --no_agent --deliver origin')
    print("# Por empresa (tarde 13:30–15:30 BRT):")
    inicio_min = 13 * 60 + 30
    passo = 11 if len(leads) > 1 else 0
    for i, (eid, d) in enumerate(leads):
        m = inicio_min + i * passo
        h, mm = divmod(m, 60)
        utc_h = (h + 3) % 24
        s = slug(eid)
        print(f'cronjob create --name "revisar-{s}-{HOJE}" --schedule "{HOJE}T{utc_h:02d}:{mm:02d}:00" --script revisar_{s}.sh --no_agent --deliver origin')


if __name__ == "__main__":
    main()
