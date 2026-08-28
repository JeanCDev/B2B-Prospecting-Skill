# Evidence Model — FATO × HIPÓTESE × DOR CONFIRMADA × INFERÊNCIA

> O Hermes só decide com base em evidência. Toda informação comercial relevante
> tem um **tipo** e uma **origem** (source). Informação inferida NUNCA é tratada
> como confirmada.

## 1. Quatro tipos de evidência

| Tipo | Significado | Pode basear decisão sozinha? |
|------|-------------|------------------------------|
| `FACT` | Confirmado diretamente (prospect disse, site oficial, documento) | Sim |
| `HYPOTHESIS` | Inferência a partir de segmento/contexto/perfil | Não — precisa de validação |
| `PAIN_CONFIRMED` | O prospect reconheceu o problema explicitamente | Sim (é a base da qualificação) |
| `INFERENCE` | Conclusão derivada de múltiplas evidências | Parcial — registre as fontes |

**Regra de ouro:** não promova `HYPOTHESIS` → `FACT`/`PAIN_CONFIRMED` sem
confirmação do prospect (ou fonte primária). Se o prospect contradiz a hipótese,
**invalida** — não insiste (ver Caso H nos testes de comportamento).

## 2. Origem (source) e confiança

Toda evidência carrega a origem. Prioridade (quanto mais perto da fonte
primária, maior a confiança):

```
1. prospect_message          (ele disse / escreveu)
2. prospect_provided_info    (preencheu dado, enviou arquivo)
3. company_public_information (site, LinkedIn, portal)
4. enrichment                 (CNPJ, dados de mercado)
5. segment_pattern           (padrão de mercado / vertical)
6. agent_inference            (o agente deduziu)
```

Quanto mais distante da fonte primária, menor a `confidence`. Uma hipótese de
dor derivada de `segment_pattern` tem confiança bem menor que uma dor dita pelo
próprio prospect (`prospect_message`, confidence 1.0).

## 3. Formato recomendado (JSON)

Represente cada evidência de forma estruturada (no campo `observacoes` como
bloco `## Evidências`, ou em memória durante a conversa):

```json
{
  "claim": "A empresa recebe documentos pelo WhatsApp",
  "type": "pain_confirmed",
  "source": "prospect_message",
  "confidence": 1.0,
  "timestamp": "2026-08-27"
}
```

```json
{
  "claim": "A empresa provavelmente recebe muitos documentos",
  "type": "hypothesis",
  "source": "segment_pattern",
  "confidence": 0.55,
  "timestamp": "2026-08-27"
}
```

## 4. Onde vive a evidência

- **Em memória**, durante a conversa: o agente mantém a lista de evidências para
  decidir a Next Best Action.
- **No pipeline**, ao atualizar o lead (`scripts/atualizar_pipeline.py`): os
  campos estruturados `pain`, `pain_confirmed`, `pain_confidence`, `impact`,
  `impact_confidence`, `current_solution`, `budget_signal`, `objection_type`,
  `loss_reason` já carregam o desdobramento das evidências mais importantes.
- **Em `observacoes`**: o papel é **log humano / contexto**, não banco de dados.
  Use um bloco opcional `## Evidências` para registrar o histórico de claims que
  não cabem nas colunas (ex.: múltiplas hipóteses, invalidações). Nunca enterre
  `product`/`pain`/`stage`/intenção/next_action só em texto livre — eles têm
  coluna dedicada.

## 5. Exemplo de raciocínio

```
HIPÓTESE (segment_pattern, 0.55): "contabilidade recebe muitos documentos"
  ↓ prospect responde
FATO/PAIN_CONFIRMED (prospect_message, 1.0): "recebemos tudo no WhatsApp"
  → hipótese validada, vira dor confirmada
  → próxima evidência faltante: impacto (volume/tempo)
```

## 6. Anti-padrão

- ❌ "Como é contabilidade, com certeza perde documento." (hipótese como fato)
- ✅ "Contabilidades costumam acumular NF/SPED — vocês sentem isso?" (hipótese
  apresentada como suspeita, à espera de confirmação)
