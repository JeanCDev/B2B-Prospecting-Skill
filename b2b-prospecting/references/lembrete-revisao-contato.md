# Lembrete de revisão/abordagem por empresa (padrão 13/08/2026)

Quando o Jean pedir "agenda pra amanhã revisar os e-mails e entrar em contato pelas redes",
NÃO agende manualmente N jobs soltos. Use o gerador:

```bash
python3 ~/.hermes/skills/business/b2b-prospecting/scripts/agendar_revisao_contato.py --auto-hoje
# ou empresas específicas:
python3 ~/.hermes/skills/business/b2b-prospecting/scripts/agendar_revisao_contato.py --ids CONTJET GRUPO-ESTEVES VANCRIS
```

Ele cria em `~/.hermes/scripts/`:
- `revisar_emails_contabilidade.sh` — lembrete GERAL (manhã): lista os `email-*.html` pra revisar.
- `revisar_<slug>.sh` — 1 por empresa: caminho do e-mail + mensagem WhatsApp copy-paste +
  convite LinkedIn validado + **canais disponíveis** (wa.me DO PROSPECT, e-mail, LinkedIn, IG, FB).

E imprime os comandos `cronjob create` pro agente rodar (a ferramenta cronjob é do agente,
não chamável de dentro do script).

## Regras que o gerador já aplica (não reinventar)

1. **`wa.me` do lembrete = número DO PROSPECT.** O Jean clica e abre a conversa com *ele* no
   próprio zap. NUNCA apontar para `5547984952690` (Jean) — ele abriria conversa consigo mesmo.
   O script valida: se achar `5547984952690` em qualquer `revisar_*.sh`, aborta.
2. **Janela horária (corrigido 13/08):** NUNCA após ~18h BRT. Padrão aprovado:
   - Geral às **09:00 BRT** (= 12:00 UTC)
   - Empresas espalhadas **13:30–15:30 BRT** (16:30–18:30 UTC), ~11 min de intervalo (BRT = UTC−3 → somar +3h no `schedule`).
3. **`no_agent=true`** (script-only, zero tokens) + **`deliver=origin`**.
4. **NUNCA enviar e-mail direto** pelo lembrete — só mostra o material; o Jean aprova e o
   Hermes dispara sob demanda com `--from jean` (ver REVISÃO ANTES DO ENVIO no SKILL.md).

## Verificação pós-geração

```bash
# nenhum lembrete pode apontar pro Jean:
grep -l "5547984952690" ~/.hermes/scripts/revisar_*.sh && echo "❌ ERRO" || echo "✅ ok"
# todos devem apontar pro prospect (ex. Contjet 5511944456316):
grep -oE "wa\.me/[0-9]+" ~/.hermes/scripts/revisar_contjet.sh
```

## Caveat do `--auto-hoje`

Só pega leads com `status=mapeado` E `data_prospeccao=HOJE` no pipeline. Se rodar num dia
depois do enriquecimento, diz "Nenhum lead" — use `--ids` explícitos nesse caso.

## FLUXO DO COMANDO "Enviar" (padrão 13–14/08, validado em 10/11 envios)

Quando o Jean responde **"Enviar"** a um lembrete ou pede "manda o e-mail da X":

1. Abrir o dossiê da empresa e pegar o **e-mail CONFIRMADO** (com fonte no dossiê).
2. Se NÃO houver e-mail no dossiê: **NÃO invente** `contato@empresa.com.br`. O Jean costuma
   fornecer o e-mail no chat (ex.: Inovus=`contato@inovuscontabilidade.com`,
   ANEXO=`proposta@anexoconsultoria.com.br`, RN=`contato@contabilidadern.com.br`). Aguarde/pergunte.
3. **Validar antes de disparar** (evita bounce): formato `^[^@]+@[^@]+\.[^@]+$` E
   `dig +short <dominio> MX` retornando registros (Google/Locaweb = domínio real).
4. Enviar: `python3 ~/.hermes/scripts/send_email.py --from jean --para <email> --assunto "Automação de atendimento no WhatsApp — <Empresa>" --html email-<slug>.html`
5. **NUNCA** enviar e-mail de proposta pro próprio e-mail do Jean (preview é só `--preview-destino`).
6. Manter **tabela de status** por empresa (✅ enviado / ⏳ pendente / ⏸️ sem e-mail) e NÃO
   disparar em lote cego — o Jean manda "Enviar" um a um ou "manda todos". Empresa sem e-mail
   no dossiê fica pendente (abordar via LinkedIn/Instagram, ex.: WebGroup→`linkedin.com/company/web-group`).

**Casos desta sessão (11 contabilidades):** enviados Grupo Esteves, Carmelitas, Contabilidade
Olímpia, Pernambuco, Inovus, Belli, RN, Vancris, ANEXO; pendente WebGroup (sem e-mail → LinkedIn).
