# Estado da Oportunidade + Next Best Action

> Otimize para: **"qual é o estado atual dessa oportunidade e qual é a próxima
> ação que mais aumenta a probabilidade de venda?"** — não para "qual mensagem
> devo enviar?".

Máquina de estados, transições e NBA detalhadas em `references/next-best-action.md`.
Modelo de evidência (FACT/HYPOTHESIS/PAIN_CONFIRMED/INFERENCE) em
`references/evidence-model.md`. Loop de aprendizado em `references/sales-learning.md`.

## 1. Onde o estado vive

O estado NÃO fica mais só em texto livre. Está dividido em:

- **Colunas estruturadas do pipeline** (fonte primária de decisão):
  `status, product, fit, intent, persona, authority, pain, pain_confirmed,
  pain_confidence, impact, impact_confidence, urgency, current_solution,
  technical_constraints, budget_signal, interest, objection_type,
  objection_detail, loss_reason, next_action, next_action_reason,
  last_interaction`. O agente raciocina sobre elas diretamente.
- **`observacoes`**: log humano / contexto resumido + bloco opcional
  `## Evidências`. NÃO é banco de dados de campos críticos.

Scripts `atualizar_pipeline.py` / `adicionar_leads.py` / `migrar_pipeline.py`
já escrevem esse schema completo de 34 colunas (retrocompatível — colunas
novas vieram vazias em pipelines antigos).

## 2. Modelo de estado comercial (campos)

| Campo (coluna) | O que registrar |
|----------------|-----------------|
| `product` | Organizee / Solanis / Combo / — (indefinido) |
| `stage` (via `status`) | estágio do funil (vocabulário canônico) |
| `fit` | 0–100 (adequação ao ICP); ver seção 4 |
| `intent` | 0–100 (intenção comercial); ver seção 4 |
| `persona` | quem conversa (cargo/área) |
| `role` (via `cargo`) | cargo do contato |
| `authority` | decisor / influencia / ponte / desconhecido |
| `pain` | dor em linguagem do prospect |
| `pain_confirmed` | true / false (ele reconheceu?) |
| `pain_confidence` | 0–1 (força da confirmação) |
| `impact` | tamanho do impacto (tempo, dinheiro, risco) |
| `impact_confidence` | 0–1 |
| `urgency` | alta / média / baixa / desconhecida |
| `current_solution` | manual, WA Business, outro sistema, portal |
| `technical_constraints` | restrições de integração (se houver descoberta técnica) |
| `budget_signal` | positivo / negativo / desconhecido |
| `interest` | alto / médio / baixo / desconhecido |
| `objection_type` | ver `references/objections.md` (NO_PAIN, HAS_SOLUTION...) |
| `objection_detail` | texto da objeção |
| `loss_reason` | motivo estruturado da perda (nunca "não teve interesse") |
| `last_interaction` | data/ Canal da última interação |
| `next_action` | próxima ação concreta |
| `next_action_reason` | por que essa ação agora |

### Exemplo de estado

```
product: Solanis
status: discovery
fit: 80
intent: 30
persona: gerente comercial
authority: provável (a confirmar)
pain: mensagens repetitivas no WA
pain_confirmed: true
pain_confidence: 1.0
impact: equipe perde ~2h/dia
impact_confidence: 0.7
urgency: média
current_solution: WhatsApp Business
interest: alto
next_action: quantify_impact
next_action_reason: "Pain confirmed but business impact is still unknown."
```

## 3. Objection State (objeção é estado, não evento)

Objeções entram no estado e **não são apagadas após resolvidas**:

```text
objection_type: HAS_SOLUTION
objection_detail: "Já usamos WhatsApp Business"
confidence: 1.0
```

Ao resolver, registre o que aconteceu (gap descoberto, contra-posicionamento) em
`observacoes` — mantenha o histórico para o learning loop. Detalhe e biblioteca
em `references/objections.md`.

## 4. FIT vs INTENT (substitui o scoring numérico único)

Não some pontos de forma indiscriminada. Dois eixos independentes.

### FIT — adequação da empresa ao produto
Segmento, tamanho, estrutura, problema potencial, capacidade de compra, ICP.

### INTENT — força da intenção comercial
Respondeu, reconheceu dor, pediu info, perguntou preço, pediu demo/proposta,
urgência, decisor envolvido, implantação discutida.

> `score_quente` (coluna legada) é **outra coisa**: mede prioridade de ABORDAGEM
> no topo de funil (quem enriquecer/contatar primeiro). NÃO substitui FIT/INTENT
> na decisão comercial.

### Combinações que mudam o comportamento

| FIT | INTENT | Comportamento |
|-----|--------|---------------|
| alto | baixo | Nutrir: follow-up de conteúdo, mantém hipótese viva, não força |
| baixo | alto | Atender com cuidado: qualificar fit antes de investir |
| alto | alto | Prioridade máxima: avançar para demo/proposta |
| baixo | baixo | Arquivar / baixa prioridade |

`FIT=85 / INTENT=25` = excelente prospect, ainda frio.
`FIT=60 / INTENT=90` = prospect razoável, mas altamente engajado.
O agente age diferente em cada caso — por isso os eixos são separados.

## 5. Next Best Action

Derivada do estado (tabela completa em `references/next-best-action.md` seção 5).
Sempre com `next_action` + `next_action_reason`.

### Regra de avanço
Avançar com **dor confirmada + impacto + interesse** (e autoridade ou ponte para
o decisor). Não avançar só porque respondeu.

### Regra de recuo
Recuar quando: sem resposta após cadência, dor não identificada após 2
interações, prospect claramente sem necessidade, fora do ICP, ou objeção
persistente sem abertura.
