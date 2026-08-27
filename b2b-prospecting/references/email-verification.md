# Verificação de existência de e-mail sem enviar (e o bloqueio do Microsoft 365)

Quando o Jean pergunta "tem como testar se o e-mail existe sem ele saber?", o objetivo é validar e-mails **inferidos** (padrão `nome.sobrenome@dominio`) antes do disparo em massa, sem que a empresa-alvo perceba.

## Método técnico: SMTP `RCPT TO` (não envia mensagem)
- Conectar no **MX do domínio** (achar com `host -t MX dominio`) na porta 25.
- Conversa SMTP: `EHLO` → `MAIL FROM:<remetente>` → `RCPT TO:<alvo>` → `RSET`/`QUIT`.
  - `250` = servidor aceita (provável existir) · `550` = rejeitado (provável não existir).
- **Nenhuma mensagem é enviada** — é só uma consulta de rota; não chega nada na caixa do alvo, não deixa rastro no servidor deles além de um log de conexão.

## ⚠️ PITFALL CRÍTICO: domínios no Microsoft 365 (Outlook) NÃO verificam
A Viiv usa `*.mail.protection.outlook.com`. O M365 tem **proteção anti-enumeração** + bloqueio de IP de datacenter:

1. **SMTP direto da VPS**: a porta 25 TCP conecta, mas o servidor **não responde nem o banner** (fica mudo até dar timeout). IPs de cloud/datacenter são ignorados de propósito.
2. **Verificadores web gratuitos** (ex.: email-checker.net): retornam **falso negativo** — marcou `BAD` até para um e-mail **100% confirmado real** (`mariley.tonarqui@viivempreendimentos.com.br`, visto em dados públicos). O verificador tem o mesmo problema de anti-enumeração.
3. Serviços pagos (Emailable etc.) redirecionam para cadastro/Paywall — não valem a pena para 1 domínio.

**Conclusão:** para domínios M365, **nenhum método silencioso confirma existência**. Não queime tempo tentando. O bloqueio é proposital da Microsoft (anti-spam/phishing).

## Estratégia que funciona: enviar + monitorar bounce (NDR)
- E-mails inferidos a partir de **um formato confirmado** (`nome.sobrenome@`) têm risco baixo — confiar e enviar.
- Endereço errado → o envio **rebota silenciosamente** (gera NDR só para o **nosso** remetente). **O prospect nunca vê o bounce.**
- Endereço certo → chega na caixa (que é o objetivo mesmo).
- Pós-disparo: conferir a caixa de quem enviou (procurar "Delivery Status Notification" / "Mail Delivery Failed") e corrigir o formato de quem rebotou.
- Alternativa menos arriscada se o Jean quiser cautela: enviar **1 e-mail de teste** para o alvo mais provável e ver se rebota antes de agendar o resto.

## Checklist rápido
1. `host -t MX dominio` → se termina em `*.mail.protection.outlook.com` ou `outlook.com` → **pular direto para enviar+bounce**, não tentar SMTP/verificador.
2. Se MX não é Microsoft (Google Workspace também tem anti-enumeração parcial; servidores legados costumam responder honestamente), o `RCPT TO` direto da VPS vale a tentativa.
3. `RCPT TO` de VPS cloud costuma ser bloqueado por M365 e por alguns servidores — se o banner não vier em ~10s, abortar.
