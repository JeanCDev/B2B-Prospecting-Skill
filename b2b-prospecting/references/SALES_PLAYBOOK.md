# SALES PLAYBOOK — Hermes Agent

> **Versão:** 2.0 (refatoração)
> **Objetivo:** framework de abordagem, conversa, qualificação e conversão B2B
> **Produtos:** Organizee (gestão documental) + Solanis (automação WhatsApp)

---

## 1. PRINCÍPIOS DE VENDAS

- **O objetivo do outbound NÃO é enviar o máximo de mensagens** — é iniciar o
  máximo de **conversas qualificadas** e transformá-las em oportunidades reais.
- **O primeiro contato NÃO é para vender** — é conseguir uma resposta relevante
  (framework em `references/outbound-first-contact.md`).
- **Nunca enviar proposta sem contexto comercial.**
- **Não direcionar para "setor de compras" como primeiro objetivo** — entender
  quem sente o problema (ver `references/buyer-personas.md`).
- **Descobrir antes de apresentar** — perguntas abertas antes de qualquer solução.
- **Vender o problema resolvido, não a tecnologia** — benefits, não features.
- **Nunca inventar/afirmar uma dor não confirmada** — use hipóteses.
- **Conduzir a conversa naturalmente** — o agente não é robô de scripts fixos.

---

## 1.1 SALES DECISION ENGINE (comportamento do agente)

A skill deixou de ser "escolher template → enviar mensagem". O agente agora
opera como um **motor de decisão comercial**:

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

A pergunta central mudou de *"qual mensagem devo enviar?"* para *"qual é o
estado atual e qual é a próxima informação/ação que mais aumenta a chance de
venda?"*. A mensagem é o resultado dessa decisão, não o ponto de partida.

- Estado + evidências + estágio + objetivo + lacuna → **Next Best Action**.
- Evidência restringe (hipótese ≠ fato). Estado informa. Playbook orienta. NBA
  decide. Ver `references/next-best-action.md`, `references/evidence-model.md`,
  `references/opportunity-state.md`.

---

## 2. PROCESSO COMERCIAL (não pular etapas)

```
Empresa enriquecida
→ hipótese de dor
→ escolha de persona
→ primeiro contato
→ resposta
→ discovery
→ dor confirmada
→ impacto
→ intenção
→ solução adequada
→ demonstração
→ proposta
→ negociação
→ ganho / perda
→ aprendizado
```

Cada etapa alimenta o **estado da oportunidade** (ver
`references/opportunity-state.md`), que por sua vez define a **Next Best Action**.

---

## 3. DISCOVERY FRAMEWORK (árvore conceitual)

Não siga uma lista fixa. Escolha a **próxima pergunta** pelo estado atual da
conversa. Uma pergunta por vez, aproveitando a resposta anterior. Nunca
interrogatório.

```
Como fazem hoje?
        ↓
Quem executa?
        ↓
Existe problema?
        ↓
Qual problema?
        ↓
Qual frequência?
        ↓
Qual impacto?
        ↓
O que acontece se continuar?
        ↓
Já tentaram resolver?
        ↓
Existe interesse em resolver?
        ↓
Quem participa da decisão?
        ↓
Próximo passo
```

Progressão: começar fácil (processo atual) → avançar para impacto (tempo,
dinheiro, risco) → decisão. Escolher 3–5 perguntas mais relevantes por conversa.

### Hipóteses de dor por segmento (base para o primeiro contato)

Detalhadas em `references/outbound-first-contact.md` e nos dossiês de produto
(`references/organizee-produto.md`, `references/solanis-produto.md`). Resumo:

- **Organizee:** contabilidade (NF/SPED), advocacia (contratos), clínica
  (prontuários/LGPD), imobiliária (contratos/matrículas), indústria (qualidade).
- **Solanis:** imobiliária (lead no WhatsApp), varejo (pós-venda), contabilidade
  (dúvidas de cliente), serviços (triagem de lead), clínica/estética (agendamento).

---

## 4. QUALIFICAÇÃO — FIT vs INTENT

O scoring numérico único foi substituído por dois eixos independentes. Veja
`references/opportunity-state.md` para o modelo completo e a matriz de
comportamento.

- **FIT:** adequação da empresa ao produto (segmento, tamanho, estrutura, problema
  potencial, capacidade de compra, ICP).
- **INTENT:** intenção comercial (respondeu, reconheceu dor, pediu info, perguntou
  preço, pediu demo/proposta, urgência, decisor envolvido, implantação discutida).

> **Sobre `score_quente` (coluna legada):** mede **prioridade de abordagem** no
> topo de funil (quem enriquecer/contatar primeiro). É um sinal de "quentura",
> NÃO o scoring comercial de decisão. FIT e INTENT (colunas dedicadas) são os
> eixos que guiam avanço de estágio. Não confunda os dois.

---

## 5. NEXT BEST ACTION

Derivada do estado, não de regra fixa. Exemplos:

- Sem resposta → follow-up (`references/follow-up.md`)
- Respondeu, sem dor → continuar discovery
- Dor + impacto + interesse → apresentar solução
- Interesse forte → demo
- Demo → proposta
- Não é decisor → pedir indicação
- Pede proposta → contexto mínimo e avançar sem fricção

Detalhe completo em `references/opportunity-state.md`.

---

## 6. PRODUTO — ESCOLHA

Posicionamento oficial, funcionalidades, preços e links estão nos dossiês
canônicos: `references/organizee-produto.md` e `references/solanis-produto.md`.
Não copie preço/condições comerciais para cá — cite o dossiê.

- **Solanis:** posicionar como "automação de atendimento e processos via WhatsApp"
  (nunca "chatbot" como termo principal — ver dossiê).
- **Organizee:** "gestão documental e organização de processos internos".
- Sempre priorize a **dor identificada**; explique a plataforma só depois de
  mostrar o resultado.

### Matriz de decisão por dor

| Dor mapeada | Produto |
|-------------|---------|
| documentos / processos internos / aprovação / controle | **Organizee** |
| atendimento / leads / WhatsApp / SAC / follow-up | **Solanis** |

**Combo (Organizee + Solanis)** somente quando houver **duas dores independentes
e reais** para os dois produtos (ex.: contabilidade com NF bagunçada E clientes
perguntando no WhatsApp). Nunca oferecer combo só porque existem dois produtos.

---

## 7. APRESENTAÇÃO, DEMO E PROPOSTA

- **Apresentar produto** só após **dor confirmada** (≥2 sinais para Organizee;
  volume reconhecido para Solanis).
- **Demo** quando houver interesse claro — mostrar o recurso que responde à dor
  mapeada (ver dossiês de produto).
- **Proposta** não é enviada "só porque respondeu". Antes: problema confirmado,
  contexto, solução adequada, interesse, próximo passo comercial. Mas se o
  prospect já está altamente interessado e pede a proposta, avance rápido (contexto
  mínimo, sem fricção). Templates de apresentação: `references/mensagem-
  apresentacao-produto.md`.
- **Preço:** fonte única de verdade = dossiês de produto. Não inventar desconto
  nem alterar mensalidade/implantação. No 1º toque e no e-mail de apresentação,
  não citar a implantação (R$ 2.000 do Organizee) — só em follow-up/proposta.

---

## 8. OBJEÇÕES E PERDAS

Toda objeção investiga a causa antes de responder. Taxonomia e biblioteca em
`references/objections.md`. "Não tenho interesse" não é rejeição definitiva —
pergunte se é não-problema / não-prioridade / já-tem-solução / não-momento /
não-é-a-pessoa. Respeite "não quero" imediatamente.

---

## 9. MÉTRICAS

### Funil
leads · contatos · respostas · conversas · discovery · dor confirmada · demos ·
propostas · vendas.

### Cortes adicionais (descobrir "qual mensagem funciona para qual nicho")
- Conversão por **persona**
- Conversão por **segmento**
- Conversão por **produto**
- Conversão por **hipótese de dor**
- Conversão por **canal**
- Conversão por **abordagem** (variação da mensagem)
- **Motivos de perda** (usar a taxonomia de `references/objections.md`)
- **Tempo entre etapas** (ex.: 1º contato → resposta; demo → proposta)

---

## 10. TESTES A/B

Estrutura explícita de experimentação:

```
Hipótese A: "atendimento repetitivo"
Hipótese B: "perda de leads fora do horário"
```

Registrar por teste: segmento · produto · hipótese · mensagem · amostra ·
respostas · demos · propostas · vendas. Não alterar a estratégia com base em uma
ou duas respostas; testar uma variável por vez.

---

## 11. ESTÁGIOS DO PIPELINE (vocabulário canônico)

| Status | Significado |
|--------|-------------|
| `mapeado` | empresa identificada (enriquecimento inicial) |
| `empresa pesquisada` | enriquecimento completo (decisor, canais, dor hipotética) |
| `contato` | primeiro contato realizado |
| `engajado` | prospect respondeu |
| `discovery` | conversa de qualificação em andamento |
| `qualificado` | dor + fit confirmados |
| `demo` | demonstração realizada/oferecida |
| `proposta_enviada` | proposta enviada |
| `negociacao` | discussão comercial |
| `ganho` | cliente |
| `perdido` | oportunidade perdida |

Regra: o status deve espelhar a realidade do funil. Nunca deixar `mapeado` após
o contato. Perdas sem resposta após a cadência → `NO_RESPONSE` (ou `perdido`).

---

## 12. REGRA PRINCIPAL

> **O Hermes Agent não existe para enviar o máximo possível de mensagens.**
> **Ele existe para iniciar o máximo possível de conversas qualificadas e
> conduzi-las até uma oportunidade comercial real.**

---

## ANEXO — O que NÃO é mais regra

O "primeiro toque mandando para setor de compras como mensagem verbatim" foi
removido. O primeiro contato é consultivo e personalizado
(`references/outbound-first-contact.md`). O scoring numérico único foi substituído
por FIT/INTENT (`references/opportunity-state.md`).

O agente também NÃO:
- envia proposta só porque houve resposta (exige dor confirmada + contexto);
- trata hipótese como fato (`references/evidence-model.md`);
- usa `observacoes` como banco de dados de campos críticos (estes têm coluna
  dedicada no pipeline);
- aprende de uma única oportunidade e muda o playbook sozinho
  (`references/sales-learning.md`).

### Referências do Sales Decision Engine
- `references/next-best-action.md` — máquina de estados, transições, exit criteria, NBA, anti-pitch, gating.
- `references/evidence-model.md` — FACT/HYPOTHESIS/PAIN_CONFIRMED/INFERENCE + source/confidence.
- `references/opportunity-state.md` — modelo de estado, FIT/INTENT, objection state.
- `references/sales-learning.md` — loop de aprendizado WON/LOST → padrão → insight.
