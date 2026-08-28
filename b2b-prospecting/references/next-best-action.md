# Next Best Action — Sales State Machine

> Pergunta central do agente: **"Qual é o estado atual dessa oportunidade e qual
> é a próxima informação/ação que mais aumenta a probabilidade de venda?"**
> A mensagem é apenas o *resultado* dessa decisão.

## 1. Máquina de estados comercial

```text
PROSPECTED ──→ CONTACTED ──→ ENGAGED ──→ DISCOVERY
                                     │
                 ┌───────────────────┼─────────────────────┐
            NO_PAIN               BAD_FIT                PAIN_CONFIRMED
                 ↓                  ↓                        ↓
              NURTURE             LOST                  QUALIFIED
                                                          ↓
                                                        DEMO
                                                          ↓
                                                     PROPOSAL
                                                          ↓
                                                   NEGOTIATION
                                                    ↙       ↘
                                                  WON       LOST
```

Mapeamento para o vocabulário canônico do `status` (pipeline):

| Estado lógico | status CSV |
|---------------|------------|
| PROSPECTED | `mapeado` / `empresa pesquisada` |
| CONTACTED | `contato` |
| ENGAGED | `engajado` |
| DISCOVERY | `discovery` |
| QUALIFIED | `qualificado` |
| DEMO | `demo` |
| PROPOSAL | `proposta_enviada` |
| NEGOTIATION | `negociacao` |
| WON | `ganho` |
| LOST | `perdido` |
| NURTURE | `discovery` + flag (`urgency` baixa, `interest` baixo) — não é estágio separado no CSV |
| NO_PAIN / BAD_FIT | transição para `perdido` com `loss_reason` preenchido |

## 2. Regras de transição

Cada mudança de estágio exige critérios — não é automática por "respondeu".

- **CONTACTED → ENGAGED**: prospect respondeu (qualquer resposta real).
- **ENGAGED → DISCOVERY**: a resposta abriu espaço para qualificação (não é
  "não quero" definitivo).
- **DISCOVERY → QUALIFIED**: `fit` aceitável **+** `pain_confirmed=true` **+**
  `impact` conhecido ou suficientemente claro **+** `solution fit`.
- **QUALIFIED → DEMO**: solução com aderência **+** interesse suficiente
  (`interest` médio/alto).
- **DEMO → PROPOSAL**: demo realizada **+** interesse comercial; ou prospect
  pede proposta e o contexto mínimo existe.
- **PROPOSAL → NEGOTIATION**: discussão comercial iniciada.
- **QUALQUER → LOST**: só com `loss_reason` válido (baixa aderência, rejeição
  definitiva, ausência clara de necessidade, solução incompatível, ou outro
  motivo estruturado — ver `references/objections.md`).
- **QUALQUER → WON**: fechamento confirmado.

### NO_RESPONSE ≠ NO_PAIN

São situações diferentes e exigem tratamentos diferentes:
- `NO_RESPONSE` (sem resposta após cadência) → follow-up de novo ângulo →
  encerramento com `loss_reason=NO_RESPONSE`.
- `NO_PAIN` (respondeu, mas não sente o problema) → `loss_reason=NO_PAIN`,
  pode ir para NURTURE leve se houver reabertura futura.

## 3. Exit criteria (o que falta para avançar)

O agente sempre sabe "o que preciso descobrir para sair deste estágio". Esses
critérios são **guidelines de decisão**, não burocracia que impeça venda óbvia.

- **Discovery** precisa de: `current_solution` + `pain` + `pain_confirmed`.
- **Qualification** precisa de: `pain` + `impact` + `fit` + `solution fit`.
- **Demo** precisa de: `qualified` + `interest` + `solution`.
- **Proposal** precisa de: `qualified` + `interest` + `solution` + `next_step`.
- **Negotiation → WON** precisa de: aprovação + condição comercial fechada.

## 4. Information Gap (prioridade de descoberta)

Antes de gerar mensagem, identifique a **informação mais importante que falta**.
Priorize mais ou menos nesta ordem:

```
1. pain
2. pain confirmation
3. impact
4. urgency
5. solution fit
6. authority
7. buying process
8. budget
```

- Não pergunte `budget` (item 8) enquanto `pain` (1) não estiver clara — salvo
  se o prospect trouxer o assunto.
- Não abra "qual seu orçamento?" como primeira etapa.

## 5. Next Best Action (tabela de decisão)

A NBA é derivada do estado, não de regra fixa. Sempre registre
`next_action` **+** `next_action_reason`.

| Estado / lacuna | next_action |
|-----------------|-------------|
| `pain=unknown` | `discover_pain` |
| `pain_confirmed=true`, `impact=unknown` | `quantify_impact` |
| `pain`+`impact` conhecidos, `urgency=unknown` | `explore_urgency` |
| `pain`+`impact`+`urgency`, `authority=unknown` | `identify_decision_process` |
| `qualified=true`, `interest=high` | `propose_demo` |
| `demo_completed=true`, `interest=high` | `prepare_proposal` |
| `proposal_sent=true`, `no_response` | `follow_up` |
| respondeu mas sem dor | continuar discovery |
| não é decisor | pedir indicação (`identify_decision_process`) |
| pede proposta e contexto mínimo ok | `prepare_proposal` (sem fricção) |
| pede proposta e contexto insuficiente | coletar só info essencial, então `prepare_proposal` |

Exemplo estruturado:

```json
{
  "next_action": "quantify_impact",
  "next_action_reason": "Pain confirmed but business impact is still unknown."
}
```

## 6. Anti-Pitch Check (antes de enviar)

Antes de qualquer mensagem comercial, valide internamente:

```
Estou respondendo uma pergunta?
Estou fazendo discovery?
Estou explorando uma dor?
Estou conectando uma dor confirmada à solução?
Estou avançando para um próximo passo?
```

Se **nenhuma** for verdadeira e a mensagem for apenas lista de funcionalidades /
apresentação genérica / pitch solto → **reconsidere**.

## 7. Pitch Gating (quando apresentar o produto)

Não antecipar o pitch completo sem contexto:

```
antes da dor confirmada        → discovery
dor confirmada                 → explorar impacto
dor + impacto                  → conectar solução
solução + interesse            → demo
demo / interesse comercial     → proposta
```

Exceção: se o prospect perguntar diretamente "o que vocês fazem?", responda de
forma objetiva (produto em 1–2 linhas) e **retorne à descoberta**.

## 8. Como o agente opera (loop)

```
Load opportunity state
→ Load relevant evidence
→ Determine stage
→ Determine FIT
→ Determine INTENT
→ Identify information gaps
→ Determine Next Best Action
→ Validate stage transition
→ Select product context (Organizee/Solanis)
→ Generate message
→ Run anti-pitch check
→ Execute action
→ Update opportunity state
→ Record evidence
```

Detalhe de FIT/INTENT em `references/opportunity-state.md`. Aprendizado em
`references/sales-learning.md`.
