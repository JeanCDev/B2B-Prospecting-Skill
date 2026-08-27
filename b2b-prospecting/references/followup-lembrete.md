# Follow-up e lembretes pós-janela inicial (padrão 14/08)

Quando o Jean pedir follow-up das empresas que não responderam à campanha, criar 1 lembrete
`no_agent` (`followup-contabilidade-<data>.sh`) para **manhã de uma 2ª feira ou dia útil próximo**,
NUNCA à noite (regra de janela: nada após ~18h BRT). Agendar com `cronjob create`
`no_agent=true` + `deliver=origin`.

**Preferência de timing (corrigido 14/08):** o Jean quis o follow-up na **segunda de manhã,
em torno do ponto de decisão** (ex.: call com lead quente marcada p/ segunda → follow-up na
segunda 10h BRT, NÃO terça), para já agir com o resultado em mãos. Se o ponto de decisão cair
num dia, o follow-up vai na manhã desse mesmo dia ou no dia útil imediato.

## Follow-up EXCLUSIVO de lead quente (padrão Vancris, 14/08)

Se um lead específico está quente (call agendada / em negociação), crie um lembrete
**separado e exclusivo** pra ele, contendo:

1. **Link direto wa.me do PROSPECT** (clicável, abre a conversa no zap do Jean):
   `https://wa.me/55<DDD9numero>` — pegar o número do dossiê (ex.: Vancris `(51) 99289-0528` → `5551992890528`).
2. **Mensagem pronta DENTRO de bloco de código** (formato canônico: meta fora, texto dentro),
   usando a mensagem que o Jean já mandou / quer retomar.
3. **Condição de ignore:** "✅ Se a call JÁ foi confirmada: ignore este lembrete."

Exemplo de corpo do `.sh` (usar `cat <<'EOF'` para preservar o ``` no Telegram):

```bash
cat <<'EOF'
📋 FOLLOW-UP EXCLUSIVO — Vancris (17/08)

Jean, a call com a Vancris estava prevista para hoje (segunda). Se eles NÃO confirmaram até agora, manda a mensagem abaixo pra retomar.

📱 Link direto (clique p/ abrir o WhatsApp deles): https://wa.me/5551992890528

💬 Mensagem (copie do bloco):
`
Opa, obrigado pelo retorno! Trabalho com a Solanis — uma plataforma de IA que conecta o atendimento no WhatsApp de vocês e conversa com o sistema que já usam, sem trocar de plataforma.
`

✅ Se a call JÁ foi confirmada: ignore este lembrete.
EOF
```

⚠️ O `echo` com `\\n` NÃO renderiza bloco de código no Telegram — sempre usar `cat <<'EOF'`

## TÉCNICA da mensagem de retorno (corrigido 14/08 — PONTO CRÍTICO)
Mensagem de follow-up de lead quente **NUNCA deve deixar em aberto**. Regras do Jean:
- Retomar a conversa ("Retomando nossa conversa sobre...").
- Propor a call **HOJE** (ou no dia do lembrete), NÃO "nessa semana" vagamente.
- Oferecer **UM ÚNICO horário específico** ("Tenho disponível às 16h. Funciona pra vocês?"),
  NUNCA lista de opções. Aberto = lead nunca marca. Fechar dia/horário exato induz a decisão.
- A mensagem que o Jean já mandou antes (apresentação) NÃO serve de follow-up — o follow-up é um
  RETORNO novo perguntando se ainda tem interesse e fechando dia/hora.
- Tom amigável, sem compromisso.

Exemplo (Vancris, versão final aprovada 14/08):
```
Oi! Tudo bem? Retomando nossa conversa sobre a automação no WhatsApp — ainda tem interesse em bater um papo rápido pra eu te mostrar como funciona? Que tal a gente fazer essa call ainda hoje? Tenho disponível às 16h. Funciona pra vocês?
```
quando o lembrete precisa de ``` code fence. Validar rodando o script antes de agendar
(`bash ~/.hermes/scripts/followup-XXX.sh` deve imprimir o bloco ```).

Os dois lembretes (geral + exclusivo) podem coexistir no mesmo horário — o exclusivo
só dispara ação se a condição de ignore não se aplicar.

## Verificação
```bash
bash ~/.hermes/scripts/followup-contabilidade-17ago.sh   # deve imprimir bloco de código
grep -c "wa.me/5547984952690" ~/.hermes/scripts/followup-*.sh   # deve ser 0 (nunca aponta pro Jean)
```
