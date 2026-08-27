#!/usr/bin/env python3
"""
send_proposal_email.py — Envia e-mail de proposta HTML para um prospect
via Gmail API (token OAuth do Hermes).

Uso:
    python3 send_proposal_email.py \
        --para contato@empresa.com.br \
        --empresa "Nome da Empresa" \
        --nome "Jean Gomes" \
        --titulo "Senior Software Engineer" \
        --telefone "(47) 98495-2690" \
        --email "jeancarlosgomes@tutanota.com" \
        --numero-wa "5547984952690" \
        --dominio empresa.com.br \
        --dado "59 mil lotes, presença em 3 estados" \
        --servico1 "Redesign da landing page" \
        --servico2 "Otimização de performance e SEO" \
        --servico3 "Integração com WhatsApp e captação de leads" \
        [--preview]   # envia pro PRÓPRIO email do vendedor (não pro prospect)

⚠️ PITFALL do CTA: o botão wa.me SEMPRE aponta pro número do VENDEDOR
(--numero-wa) e o texto vem na VOZ DO PROSPECT → vendedor.
NUNCA aponte pro número do prospect.
"""
import sys, os, json, base64, argparse, urllib.request, urllib.parse

TOKEN = os.path.expanduser("~/.hermes/google_token.json")
CLIENT = os.path.expanduser("~/.hermes/google_client_secret.json")


def get_access_token():
    tok = json.load(open(TOKEN))
    client = json.load(open(CLIENT))["web"]
    data = urllib.parse.urlencode({
        "client_id": client["client_id"],
        "client_secret": client["client_secret"],
        "refresh_token": tok["refresh_token"],
        "grant_type": "refresh_token",
    }).encode()
    req = urllib.request.Request(tok["token_uri"], data=data, method="POST")
    resp = json.load(urllib.request.urlopen(req))
    return resp["access_token"]


def build_html(a):
    """Mensagem na voz do prospect → vendedor (botão = prospect te chama)."""
    wa_msg = f"Olá {a.nome.split()[0]}! Recebemos sua proposta de modernização do site da {a.empresa} e temos interesse em conhecer melhor. Você poderia nos passar mais detalhes? Podemos agendar uma conversa."
    wa_link = f"https://wa.me/{a.numero_wa}?text=" + urllib.parse.quote(wa_msg)
    assunto_nucleo = f"Modernização digital do site da {a.empresa} — proposta e oportunidades"
    return f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
<body style="margin:0;padding:0;background:#f4f6f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;">
  <div style="max-width:640px;margin:0 auto;padding:24px 12px;">
    <div style="background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,0.08);">
      <div style="background:linear-gradient(135deg,#0e3a5f 0%,#1a5b8f 100%);padding:36px 32px;color:#ffffff;text-align:center;">
        <div style="font-size:13px;letter-spacing:2px;text-transform:uppercase;opacity:0.85;margin-bottom:8px;">Proposta de Prospecção</div>
        <div style="font-size:28px;font-weight:700;margin-bottom:6px;">{a.empresa}</div>
        <div style="font-size:15px;opacity:0.9;">Modernização digital · Mobile-first · SEO & Leads</div>
      </div>
      <div style="padding:32px;">
        <p style="margin:0 0 16px;font-size:16px;line-height:1.7;color:#2d3748;">Olá, equipe {a.empresa}.</p>
        <p style="margin:0 0 16px;font-size:16px;line-height:1.7;color:#2d3748;">Meu nome é <strong>{a.nome}</strong>, <strong>{a.titulo}</strong>. Acompanho o trabalho de vocês há algum tempo — {a.dado}, é difícil não notar o quanto a empresa cresceu.</p>
        <p style="margin:0 0 16px;font-size:16px;line-height:1.7;color:#2d3748;">Escrevo porque identifiquei uma oportunidade concreta: <strong>o site institucional ({a.dominio}) hoje não reflete o porte da empresa</strong>. Onde 70%+ das buscas começam pelo celular, a página atual não é totalmente responsiva, tem carregamento lento e a captação de leads poderia converter muito mais.</p>
        <div style="margin:24px 0;">
          <div style="border:1px solid #e2e8f0;border-left:4px solid #1a5b8f;border-radius:8px;padding:16px 20px;margin-bottom:12px;background:#f8fafc;">
            <div style="font-size:15px;font-weight:700;color:#1a5b8f;margin-bottom:4px;">🎨 {a.servico1}</div>
            <div style="font-size:14px;line-height:1.6;color:#4a5568;">Visual moderno alinhado à marca, 100% mobile-friendly, focado em gerar contatos qualificados.</div>
          </div>
          <div style="border:1px solid #e2e8f0;border-left:4px solid #1a5b8f;border-radius:8px;padding:16px 20px;margin-bottom:12px;background:#f8fafc;">
            <div style="font-size:15px;font-weight:700;color:#1a5b8f;margin-bottom:4px;">🚀 {a.servico2}</div>
            <div style="font-size:14px;line-height:1.6;color:#4a5568;">Site mais rápido e melhor posicionado no Google para os termos do seu mercado.</div>
          </div>
          <div style="border:1px solid #e2e8f0;border-left:4px solid #1a5b8f;border-radius:8px;padding:16px 20px;background:#f8fafc;">
            <div style="font-size:15px;font-weight:700;color:#1a5b8f;margin-bottom:4px;">💬 {a.servico3}</div>
            <div style="font-size:14px;line-height:1.6;color:#4a5568;">Cada visita se transformando em contato dentro do funil de vendas.</div>
          </div>
        </div>
        <p style="margin:0 0 16px;font-size:16px;line-height:1.7;color:#2d3748;">Meu objetivo agora é simples: <strong>apresentar essa proposta e, principalmente, entender melhor o dia a dia da empresa</strong> — como funciona a operação comercial, o relacionamento com clientes e onde a tecnologia pode destravar resultados.</p>
        <p style="margin:0 0 24px;font-size:16px;line-height:1.7;color:#2d3748;">Vocês teriam <strong>15–20 minutos nos próximos dias</strong> para uma conversa rápida?</p>
        <div style="text-align:center;margin:28px 0;">
          <a href="{wa_link}" style="display:inline-block;background:#25D366;color:#ffffff;text-decoration:none;font-size:16px;font-weight:700;padding:14px 32px;border-radius:50px;">💬 Chamar no WhatsApp</a>
        </div>
        <p style="text-align:center;font-size:13px;color:#718096;margin:0 0 8px;">Interessados? Basta clicar e enviar a mensagem pronta — ela chega direto no meu WhatsApp.</p>
      </div>
      <div style="background:#f8fafc;border-top:1px solid #e2e8f0;padding:24px 32px;">
        <div style="font-size:16px;font-weight:700;color:#1a5b8f;">{a.nome}</div>
        <div style="font-size:14px;color:#4a5568;margin-bottom:10px;">{a.titulo}</div>
        <div style="font-size:14px;color:#4a5568;line-height:1.8;">
          📱 {a.telefone}<br>
          ✉️ {a.email}
        </div>
      </div>
    </div>
    <div style="text-align:center;margin-top:16px;font-size:12px;color:#a0aec0;">Enviado por {a.nome} · {a.titulo}</div>
  </div>
</body>
</html>""", wa_link, assunto_nucleo


def send(to, subject, html):
    access = get_access_token()
    from_email = "hermestwogetherbot@gmail.com"
    message = f"From: {from_email}\r\nTo: {to}\r\nSubject: =?UTF-8?B?{base64.b64encode(subject.encode()).decode()}?=\r\nMIME-Version: 1.0\r\nContent-Type: text/html; charset=UTF-8\r\n\r\n{html}"
    body = json.dumps({"raw": base64.urlsafe_b64encode(message.encode()).decode()}).encode()
    req = urllib.request.Request(
        "https://gmail.googleapis.com/gmail/v1/users/me/messages/send",
        data=body,
        headers={"Authorization": "Bearer " + access, "Content-Type": "application/json"},
        method="POST",
    )
    resp = json.load(urllib.request.urlopen(req))
    return resp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--para", default="", help="e-mail do prospect (não necessário com --preview)")
    ap.add_argument("--empresa", required=True)
    ap.add_argument("--nome", default="Jean Gomes")
    ap.add_argument("--titulo", default="Senior Software Engineer")
    ap.add_argument("--telefone", default="(47) 98495-2690")
    ap.add_argument("--email", default="jeancarlosgomes@tutanota.com")
    ap.add_argument("--numero-wa", default="5547984952690")
    ap.add_argument("--dominio", default="site.com.br")
    ap.add_argument("--dado", default="o quanto a empresa cresceu nos últimos anos")
    ap.add_argument("--servico1", default="Redesign da landing page")
    ap.add_argument("--servico2", default="Otimização de performance e SEO")
    ap.add_argument("--servico3", default="Integração com WhatsApp e captação de leads")
    ap.add_argument("--preview", action="store_true", help="envia pro próprio e-mail (pra conferir antes)")
    a = ap.parse_args()

    html, wa_link, assunto = build_html(a)
    if a.preview:
        to = a.email or "jeancarlosgomes@tutanota.com"
    else:
        if not a.para:
            sys.exit("❌ Use --para <email> para enviar ao prospect, ou --preview para teste.")
        to = a.para
    print("Enviando e-mail para:", to)
    print("Assunto:", assunto)
    print("Link WhatsApp:", wa_link[:90], "...")
    r = send(to, assunto, html)
    print("✅ E-MAIL ENVIADO! Message ID:", r.get("id"))


if __name__ == "__main__":
    main()
