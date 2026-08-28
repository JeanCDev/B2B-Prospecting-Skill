# Objeções e Perdas (Classificadas)

> Toda objeção deve tentar **descobrir a causa antes de responder**. Não argumente
> contra a objeção — investigue.

## Antes de responder (passo universal)

Faça uma pergunta natural para classificar a causa raiz:

- Não existe problema?
- Não é prioridade agora?
- Já possui solução que resolve?
- Não é o momento?
- Não é a pessoa responsável?

Respeite imediatamente quando o prospect claramente não quiser continuar.

## Taxonomia de objeções e perdas

Use estas categorias para registrar e aprender (ver `references/opportunity-state.md`
e métricas no `SALES_PLAYBOOK.md`):

| Categoria | Quando usar |
|-----------|-------------|
| `NO_PAIN` | Não sente o problema / não é relevante |
| `NO_TIMING` | Problema existe, mas não é prioridade agora |
| `NO_BUDGET` | Sem orçamento / caro demais no momento |
| `HAS_SOLUTION` | Já usa algo que resolve (ou acha que resolve) |
| `COMPETITOR` | Já está com concorrente / escolheu outra opção |
| `NO_AUTHORITY` | Não decide sozinho / não é a pessoa certa |
| `BAD_FIT` | Fora do ICP / produto não se adequa |
| `NOT_PRIORITY` | Há coisas mais urgentes na frente |
| `NO_RESPONSE` | Sem resposta após a cadência de follow-up |
| `UNKNOWN` | Não foi possível classificar |

## "Não tenho interesse" NÃO é rejeição definitiva

Não trate como fim de conversa automaticamente. Pergunte, de forma natural, se é:
não é problema, não é prioridade, já tem solução, não é o momento, ou não é a
pessoa responsável. Se houver abertura, registre a categoria e mantenha um
follow-up leve. Se for claro "não quero", encerre com elegância.

## Objection State — a objeção é estado, não evento

Registre a objeção no pipeline (`objection_type` + `objection_detail`) e **não a
apague ao resolvê-la**. Mantenha o histórico em `observacoes` (o que foi
descoberto, o gap, o contra-posicionamento). Isso alimenta o learning loop
(`references/sales-learning.md`).

```text
objection_type: HAS_SOLUTION
objection_detail: "Já usamos WhatsApp Business"
confidence: 1.0
```

Após resolução, registre o desfecho (ex.: "gap: não centraliza nem audita" ou
"mantido, sem abertura" → `loss_reason` adequado).

## Lost Reason — toda perda tem motivo estruturado

Nunca registre só "não teve interesse". Classifique com a taxonomia acima em
`loss_reason`. Se o motivo não foi descoberto de fato, use `UNKNOWN` — não
invente. Relação com o estado em `references/opportunity-state.md`.

## Biblioteca de respostas (investigue antes)

### Já tem sistema / usa WhatsApp Business
> "Ah, legal! E hoje está resolvendo direitinho? O [problema específico] está
> coberto?" → se não resolver, explore o incômodo residual.

### Agora não
> "Sem problema. O que está rolando de mais urgente agora?" → agenda follow-up
> com prazo.

### É muito caro
> "Caro comparado a quê? Comparando com o tempo que a equipe gasta em [tarefa]?"
> → entenda o contexto; não invente desconto.

### Não sou eu quem decide
> "Entendi. E quem seria a pessoa que decide isso?" → peça indicação/ponte,
> mantendo o contexto.

### Não quero chatbot
> "Não é bem um chatbot — é automação de atendimento e processos via WhatsApp.
> Responde as perguntas repetitivas sozinho, 24h, e passa pra pessoa só quando
> precisa." → reposiciona; explora o receio.

### Manda uma proposta
> "Posso mandar! Mas me ajuda com o básico: qual o problema principal que vocês
> querem resolver? Assim direciono melhor." → se insistir, envie overview com
> contexto mínimo; não crie fricção desnecessária.

### Não precisamos / não vejo problema
> "Beleza. E como vocês fazem hoje para [problema]? Está funcionando bem assim?"
> → valida se realmente não há dor.
