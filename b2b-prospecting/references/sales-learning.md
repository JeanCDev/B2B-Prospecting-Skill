# Sales Learning Loop — do caso isolado ao padrão validado

> O aprendizado NÃO altera o Sales Playbook automaticamente com base em uma única
> oportunidade. Pipeline: `observação → padrão → insight validado → playbook change`.

## 1. Extração de sinal (WON / LOST)

Toda oportunidade que chega a `ganho` ou `perdido` gera um registro estruturado.
Os campos do pipeline já fornecem quase tudo (sem ML, só dados tratáveis):

```json
{
  "segment": "accounting",
  "product": "solanis",
  "persona": "operations_manager",
  "pain_hypothesis": "document_collection",
  "pain_confirmed": true,
  "objection": null,
  "result": "won"
}
```

Para perdas, classifique o motivo (`loss_reason`, ver `references/objections.md`):

```json
{
  "segment": "accounting",
  "product": "solanis",
  "pain_hypothesis": "generic_chatbot",
  "pain_confirmed": false,
  "loss_reason": "NO_PAIN",
  "result": "lost"
}
```

### Campos usados para o sinal
- `segment` ← `setor`
- `product` ← `product`
- `persona` ← `persona`
- `pain_hypothesis` / `pain_confirmed` ← `pain` + `pain_confirmed`
- `objection` ← `objection_type`
- `loss_reason` ← `loss_reason`
- `result` ← `status` (`ganho` / `perdido`)
- `authority`, `fit`, `intent`, `urgency` completam o contexto

## 2. O que esses dados permitem descobrir (depois de acumulados)

- quais segmentos convertem;
- quais dores convertem;
- quais personas convertem;
- quais abordagens convertem;
- quais objeções são frequentes;
- quais produtos têm maior aderência;
- quais hipóteses de dor são ruins (muitas `NO_PAIN`).

## 3. Disciplina de aprendizado

```
1 observação (1 WON/LOST)         → apenas registro, NÃO muda regra
10 perdas semelhantes (padrão)    → levanta hipótese de ajuste
amostra suficiente + consistência → insight
insight validado pelo Jean        → alteração do playbook
```

- NÃCA mude `SALES_PLAYBOOK.md`, templates ou regras com base em 1–2 casos.
- Não "aprenda" de forma caótica: só promova a playbook após padrão consistente
  e validação humana (ver guard-rail em `SKILL.md` — mudanças de conteúdo precisam
  aprovação do Jean).
- Hipóteses invalidadas (ex.: Caso H — "recebemos tudo automatizado") entram como
  `pain_confirmed=false` / `loss_reason` apropriado e ajudam a calibrar a taxa de
  acerto das hipóteses por segmento.

## 4. Onde registrar

- Sinal estruturado: colunas do pipeline (já suficientes para análise futura).
- Notas qualitativas do caso: bloco `## Aprendizado` em `observacoes` (texto
  livre, humano — não vira regra sozinho).
