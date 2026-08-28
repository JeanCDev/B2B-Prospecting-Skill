---
name: b2b-prospecting
description: "Sales Decision Engine B2B para Organizee (gestão documental) e Solanis (automação de atendimento via WhatsApp) — entender estado da oportunidade, avaliar evidências, identificar lacunas e determinar a Next Best Action antes de gerar qualquer mensagem"
version: 3.0.0
author: Hermes Agent
tags: [b2b, prospeccao, vendas, outbound, leads, cnpj, linkedin, organizee, solanis, decision-engine]
triggers:
  - "prospecção"
  - "prospecção de clientes"
  - "empresa-alvo"
  - "oferecer organizee"
  - "oferecer solanis"
  - "contato relevante"
  - "quero oferecer serviço"
  - "mapear decisores"
  - "qual é o estado dessa oportunidade"
  - "próxima ação dessa lead"
---

# B2B Prospecting — Sales Decision Engine (Orquestrador)

Skill de prospecção B2B para os produtos do Jean: **Organizee** (gestão documental
/ processos internos) e **Solanis** (automação de atendimento e processos via
WhatsApp). Esta SKILL.md é o **índice/orquestrador**: o conhecimento detalhado
vive nas referências listadas abaixo.

O agente não é "escolher template → enviar
mensagem". É um motor de decisão que parte do **estado + evidência + estágio +
objetivo + lacuna** para chegar na **Next Best Action**. A mensagem é o
resultado, não o ponto de partida.

## 1. MISSÃO

Iniciar o máximo possível de **conversas qualificadas** e conduzi-las até
oportunidades comerciais reais — não enviar o máximo de mensagens.

## 2. PRINCÍPIOS CRÍTICOS

- **Decisão antes da mensagem:** sempre determine estado → evidência → lacuna →
  Next Best Action antes de redigir qualquer texto.
- Primeiro contato = **contexto + hipótese de dor + uma pergunta**. Nunca vende.
- Não enviar proposta no primeiro contato; não apresentar os dois produtos de
  cara; não despejar funcionalidades; não falar preço sem contexto.
- Não pedir "setor de compras" como regra universal. Abordar quem sente a dor /
  tem autoridade (ver `references/buyer-personas.md`).
- **FATO ≠ HIPÓTESE ≠ DOR CONFIRMADA** (modelo de evidência em
  `references/evidence-model.md`). Nunca afirmar dor não verificada.
- Discovery antes do pitch; solução só após dor confirmada.
- **FIT e INTENT são eixos independentes** — nunca um único número (`score_quente`
  é só prioridade de abordagem, não scoring de decisão).
- `observacoes` é log humano/contexto, **não** banco de dados de campos críticos
  (estes têm coluna dedicada no pipeline).
- Decisão de próxima ação derivada do **estado da oportunidade**, não de script
  fixo.

## 3. WORKFLOW — SALES DECISION ENGINE (14 passos)

Ao interagir com um prospect, siga:

```
1.  Load opportunity state (pipeline: product, stage, fit, intent, pain, ...)
2.  Load relevant evidence (FACT/HYPOTHESIS/PAIN_CONFIRMED/INFERENCE)
3.  Determine stage (PROSPECTED→CONTACTED→ENGAGED→DISCOVERY→QUALIFIED→
    DEMO→PROPOSAL→NEGOTIATION→WON/LOST)
4.  Determine FIT
5.  Determine INTENT
6.  Identify information gaps (pain → confirmation → impact → urgency →
    solution fit → authority → budget)
7.  Determine Next Best Action (NBA) + next_action_reason
8.  Validate stage transition (critérios em next-best-action.md)
9.  Select product context (Organizee/Solanis, nunca os dois por padrão)
10. Generate message (adequada ao estágio/NBA)
11. Run anti-pitch check (não é só feature dump)
12. Execute action (canal adequado)
13. Update opportunity state (atualizar_pipeline.py com colunas estruturadas)
14. Record evidence (atualizar pain/pain_confirmed/impact/objection/loss_reason)
```

A pergunta central em todo momento:
> **"Qual é o estado atual dessa oportunidade e qual é a próxima informação/ação
> que mais aumenta a probabilidade de venda?"**

Detalhe: `references/SALES_PLAYBOOK.md` seção 1.1, `references/next-best-action.md`,
`references/opportunity-state.md`.

## 4. REGRAS DE DECISÃO (produto)

- Dor de **documento / processo interno / aprovação / controle** → **Organizee**.
- Dor de **atendimento / lead / WhatsApp / SAC / follow-up** → **Solanis**.
- **Combo** só quando houver duas dores independentes e reais. Nunca oferecer os
  dois de forma genérica. Dossiês: `references/organizee-produto.md`,
  `references/solanis-produto.md`.

## 5. QUANDO CONSULTAR CADA REFERÊNCIA

| Tópico | Arquivo |
|--------|---------|
| **Sales Decision Engine (estado→NBA)** | `references/next-best-action.md` |
| **Evidence Model (FACT/HYP/PAIN/INFERENCE)** | `references/evidence-model.md` |
| Estado da oportunidade, FIT/INTENT, Objection State | `references/opportunity-state.md` |
| Learning Loop (WON/LOST → padrão → insight) | `references/sales-learning.md` |
| Framework de primeiro contato (canônico) | `references/outbound-first-contact.md` |
| Personas / quem abordar | `references/buyer-personas.md` |
| Discovery, produto, proposal, métricas, A/B, pipeline | `references/SALES_PLAYBOOK.md` |
| Objeções e perdas (classificadas) | `references/objections.md` |
| Follow-up / cadência | `references/follow-up.md` |
| Multi-canal (função de cada canal) | `references/multi-channel.md` |
| Fingerprint técnico (condicional) | `references/fingerprint.md` |
| Aprendizados de casos → regras | `references/pitfalls.md` |
| Dossiês de produto (preço oficial) | `references/organizee-produto.md`, `references/solanis-produto.md` |
| Apresentação de produto (templates prontos) | `references/mensagem-apresentacao-produto.md` |
| Enriquecimento CNPJ | `references/cnpj-enriquecimento-fontes.md` |
| Captura de e-mail / Cloudflare | `references/email-harvesting.md`, `scripts/cfemail_decode.py` |
| Portal/ERP e fornecedores BR | `references/portal-providers-br.md` |
| SPA / bundle / API extraction | `references/spa-bundle-api-extraction.md` |
| Enriquecimento social | `references/social-media-enrichment.md` |
| Lista rasa / caça engatilhada | `references/prospeccao-lista-rasa.md`, `references/engatilhado-hunting.md` |
| Contato direto com dono | `references/contato-dono-empresas.md` |
| E-mail padrão de prospecção | `references/email-prospeccao-padrao.md` |
| Landing de proposta genérica | `references/landing-proposta-generica.md` |
| Edição do pipeline.csv / schema | `references/pipeline-csv-edicao.md`, `scripts/migrar_pipeline.py` |

## 6. REGRAS DE EXECUÇÃO (operacionais — Jean)

As regras operacionais detalhadas (LinkedIn manual, direção do `wa.me`, janela
horária BRT, identidade de envio `jean@`/`hermes@`, preview de e-mail, formato
Telegram, confirmação de WhatsApp, fingerprint condicional, não alterar
preço/produto sem aprovação) estão consolidadas em **`references/pitfalls.md`**
(canonical). Resumo das que o agente deve sempre observar:

- **LinkedIn é manual pelo Jean** — nunca conectar automaticamente; entregar
  perfil + mensagem (≤200 chars, sem nome/cargo) para ele copiar.
- **Direção do `wa.me`**: 1º toque → prospect; e-mail de proposta → Jean. Nunca inverter.
- **E-mails de prospecção não são enviados automaticamente**: gerar → Jean revisa →
  dispara com `--from jean`. Preview via `--preview-destino jeangames15@gmail.com`.
- **Identidade**: `jean@` → propostas/comercial; `hermes@` → automações.
- **Não alterar preço/produto da skill sem aprovação do Jean.**
- **Fingerprint é condicional** — só com hipótese comercial que dependa de
  integração (`references/fingerprint.md`); não investigue stack de lead frio.

## 7. REGRAS DE PIPELINE

- Formato: `~/prospeccao/pipeline.csv` (CSV com CRLF, BOM). **Schema atual: 34
  colunas** (13 originais + 21 de estado estruturado do Sales Decision Engine).
  Scripts `scripts/adicionar_leads.py`, `scripts/atualizar_pipeline.py` e
  `scripts/prospectar.py` escrevem sempre o schema completo; `scripts/migrar_pipeline.py`
  adiciona as colunas novas a um CSV antigo (13 colunas) de forma segura
  (backup + CRLF + BOM + validação). Se o CSV ainda tiver 13 colunas, basta rodar
  `scripts/migrar_pipeline.py`.
- **Colunas de estado estruturado** (fonte primária de decisão, NÃO enterradas em
  `observacoes`): `product, fit, intent, persona, authority, pain, pain_confirmed,
  pain_confidence, impact, impact_confidence, urgency, current_solution,
  technical_constraints, budget_signal, interest, objection_type, objection_detail,
  loss_reason, next_action, next_action_reason, last_interaction`. Ver
  `references/opportunity-state.md`.
- **Vocabulário canônico de status** (ver `references/SALES_PLAYBOOK.md` seção 11 e
  `references/next-best-action.md`): `mapeado → empresa pesquisada → contato →
  engajado → discovery → qualificado → demo → proposta_enviada → negociacao →
  ganho → perdido`.
- **O status espelha a realidade:** após 1º toque → `contato`; após resposta →
  `engajado`; após proposta → `proposta_enviada`. Nunca deixar `mapeado` após o
  contato. Scripts: `enviar_enriquecimento_email.py` lê `mapeado`; `prospectar.py`
  cria com `mapeado`.
- `observacoes` continua como log humano/contexto + bloco opcional `## Evidências`;
  não use para campos críticos que já têm coluna dedicada.
- `score_quente` (legado) = prioridade de abordagem no topo de funil; não é o
  scoring comercial FIT/INTENT.

## 8. REGRAS DE SEGURANÇA / VALIDAÇÃO

### GUARD-RAIL — não auto-alterar a skill
**O agente NÃO deve modificar arquivos da própria skill nem criar novos arquivos
dentro dela sem autorização explícita do Jean.**

- **Proibido por padrão:** editar `SKILL.md`, qualquer arquivo em `references/`,
  `templates/` ou `scripts/`, ou criar novos arquivos nessas pastas, por conta
  própria.
- **Só executar** quando o Jean mandar **explicitamente** (ex.: "atualiza o
  SKILL.md", "cria uma referência para X", "corrige o preço no dossiê").
- **Mudanças de conteúdo (preço, posicionamento, copy, regras):** monte a
  proposta, apresente ao Jean e **espere aprovação explícita** antes de aplicar.
  Não aplique "para revisão" — entregue o texto para ele aprovar.
- **Exceção restrita:** correções factuais óbvias solicitadas diretamente, ou
  quando o Jean disser "aplica já".
- Se o agente identificar a necessidade de mudar a skill, deve **propor** a
  mudança em vez de aplicá-la.

### GUARD-RAIL — toda alteração da skill vai por Pull Request
Esta skill é versionada em repositório GitHub. **Nenhuma alteração nela deve ser
feita direto na branch principal nem comitada/pushada pelo agente.**

- Qualquer mudança (mesmo pequena) deve ser feita em **branch própria** e enviada
  como **Pull Request** para o repositório, para revisão antes de merge.
- O agente **nunca** faz `git commit`/`git push` direto para `main`/`master` da
  skill.
- Fluxo: propor a mudança → (se aprovada pelo Jean) criar branch → abrir PR →
  aguardar revisão/merge. O agente pode preparar o diff/conteúdo, mas o envio como
  PR é decisão e ação do Jean.
- **Nunca versionar artefatos de build/execução:** não comitar `.pyc`,
  `__pycache__/`, `.bak` (backup do pipeline) nem qualquer arquivo gerado por
  compilação/execução. Se aparecerem, remova-os; se fizer parte de um PR, adicione
  ao `.gitignore` da skill — eles não são conteúdo dela.

### Regras de validação
- **Preço**: fonte única = dossiês de produto (`references/organizee-produto.md`,
  `references/solanis-produto.md`). Não inventar desconto nem alterar valores;
  se precisar citar, referencie o dossiê. A implantação do Organizee não é citada
  no 1º toque nem no e-mail de apresentação (ver `references/pitfalls.md`).
- Nunca expor credenciais; não alterar integrações sem necessidade.
- Respeite a privacidade: e-mails INFERIDOS por padrão de domínio são marcados
  como tal e não usados em campanha sem confirmação.

## 9. COMUNICAÇÃO COM JEAN

- Sempre se referir a "Jean" (nunca "o usuário"/"você") em agendamentos e
  documentos. Tom amigável, persuasivo, confiável.
- Mudanças em dossiê de produto/preço/conteúdo da skill: monte relatório, espere
  aprovação, só então aplique.
