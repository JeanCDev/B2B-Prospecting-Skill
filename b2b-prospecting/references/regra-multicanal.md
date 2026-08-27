# REGRA MULTICANAL — Prospecção B2B (v1, 05/08/2026)

> Objetivo: ao engatilhar uma empresa, **multiplicar os canais de contato** (e-mail + WhatsApp + LinkedIn pessoal + LinkedIn da empresa + redes sociais) para maximizar a chance de o decisor ver. Um canal frio sozinho tem ~1-3% de resposta; o combo sobe isso para 15-30%.

## Princípio geral
**Nunca dependa de UM canal.** Para cada empresa engatilhada, montar o kit completo de contato ANTES de agendar qualquer disparo.

## Checklist obrigatório por empresa

### 1. E-mail (base — prova de pesquisa)
- [ ] 1+ e-mail CONFIRMADO (ReceitaWS, ConsultaSocio, site, matéria) → destinatário principal
- [ ] E-mails INFERIDOS pelo padrão de domínio (`nome@dominio` quando há um e-mail real do domínio) → destinatários adicionais
- [ ] Assunto com ângulo da empresa (dado real + dor), CTA WhatsApp com mensagem pré-preenchida
- [ ] HTML sem rodapé "Enviado por Hermes", identidade `--from jean`

### 2. WhatsApp (o canal que dono de loteadora atende)
- [ ] Número comercial confirmado (site/Receita/ConsultaSocio)
- [ ] Mensagem curta e chamativa (≤ 300 chars), citando **o site da empresa** e **o sistema/portal que eles usam**
- [ ] Link direto `https://wa.me/<55DDDnumero>?text=<urlencoded>` já com a mensagem preenchida
- [ ] Agendado em **horário comercial BRT** (09:00–17:00), preferencialmente não batendo com o horário do e-mail

### 3. LinkedIn pessoal (o canal que alcança o DECISOR)
- [ ] Perfis dos donos/sócios/diretores localizados (busca no Google + LinkedIn)
- [ ] Mensagem de conexão **≤ 200 chars** (limite do LinkedIn), sem nome/cargo, com gancho da empresa
- [ ] Link direto para cada perfil no aviso

### 4. LinkedIn da empresa / redes sociais (presença + legitimidade)
- [ ] Página da empresa no LinkedIn (se houver) → seguir, comentar no último post, mensagem na caixa da página
- [ ] Instagram/Facebook oficiais (se houver) → seguir + DM ou comentário
- [ ] Isso gera "social proof" e deixa rastro de interesse antes do contato direto

## Sequência ideal de abordagem (timing)
1. **Dia 0 — e-mail** (horário comercial, ângulo + prova de pesquisa)
2. **Dia 0/1 — LinkedIn pessoal** (conexão + mensagem curta; o dono vê o convite, reconhece a empresa do e-mail)
3. **Dia 1 — WhatsApp** (mensagem curta com link direto; reforço com o e-mail já na caixa)
4. **Dia 1/2 — LinkedIn da empresa + redes sociais** (seguir + comentar → presença contínua)
5. **Dia 3 — follow-up** (retomar o canal que teve mais sinal)

## Regra dos avisos ao Jean (HUMANO envia, Hermes avisa)
- Os avisos são **crons one-shot `no_agent`** com script `.sh` que imprime: empresa, mensagem pronta, link `wa.me` ou link do perfil LinkedIn.
- **Lembretes para acessar a PÁGINA DA EMPRESA (regra Jean 07/08):** quando o aviso tem por objetivo o Jean **acessar a página da empresa** (LinkedIn company page, site, portal do cliente) e agir, o script **DEVE imprimir**:
  1. o **link direto da página** (URL completa, clicável), e
  2. a **mensagem pronta seguindo o padrão de mensagem de página da empresa** (até 750 chars: prova de pesquisa + dor + solução + CTA — ver `linkedin-company-page-message.md`).
  Não entregar só "revisar a empresa X" — entregar o link + o texto. **Conexões LinkedIn mantêm o padrão próprio** (convite ≤200 chars, sem nome/cargo, validado por `validate_connection.py`). WhatsApp de lembrete pode ser mais detalhado (até ~600 chars) com link `wa.me` direto.
- **Horários variados** (não todos iguais): intercalar WhatsApp e LinkedIn em horários diferentes para cada empresa; espaço de ~1h+ entre canais da mesma empresa.
- Fuso: o cron do Hermes interpreta schedule em **UTC** (BRT = UTC−3). Ao agendar para Xh BRT, usar `X+3` no horário UTC.
- Entrega: `deliver=origin` para o aviso chegar no chat do Jean.

## Padrão de arquivos
- Mensagens/avisos: `~/.hermes/scripts/aviso_wa_<empresa>.sh` e `aviso_li_<empresa>.sh`
- Scripts de disparo: `~/.hermes/scripts/disparo_<empresa>.sh` (1 chamada `send_email.py` por destinatário)
- Contatos consolidados: `~/prospeccao/contatos/contatos_<n>_empresas.md`

## Verificação
- [ ] Links `wa.me` testados (abrem com mensagem)
- [ ] Mensagens LinkedIn ≤ 200 chars (script `validate_connection.py`)
- [ ] Sintaxe dos `.sh` OK (`bash -n`)
- [ ] Cron `list` confirmando horários em UTC corretos
