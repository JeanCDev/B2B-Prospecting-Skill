# Outbound de Primeiro Contato (Canônico)

> **Princípio central:** o objetivo do outbound NÃO é enviar o máximo de mensagens.
> É iniciar o máximo de **conversas qualificadas** e transformá-las em oportunidades reais.

## O que o primeiro contato NÃO deve fazer

- Enviar proposta.
- Apresentar todos os produtos de uma vez.
- Despejar funcionalidades / lista de recursos.
- Falar de preço sem contexto.
- Pedir automaticamente pelo setor de compras.
- Presumir que o interlocutor não é decisor.
- Afirmar uma dor que não foi confirmada.

## O framework do primeiro contato

Todo primeiro contato segue este formato mínimo:

```
CONTEXTO
+
HIPÓTESE DE DOR
+
UMA PERGUNTA
```

- **CONTEXTO:** mostre que pesquisou a empresa (segmento, nicho, dado real do
  enriquecimento). Prova que a mensagem não é spam.
- **HIPÓTESE DE DOR:** um possível problema baseado no contexto. É uma suspeita,
  não um fato.
- **UMA PERGUNTA:** aberta, simples, que convide o prospect a falar do processo
  atual. A pergunta é o motor da resposta.

### Exemplo (genérico)

```
Oi, [NOME]! Vi que a [EMPRESA] trabalha com [CONTEXTO].

Tenho conversado com empresas do segmento sobre [HIPÓTESE DE DOR].

Como vocês fazem isso hoje?
```

### Exemplo — Solanis (atendimento WhatsApp)

```
Oi, [NOME]! Acompanho o movimento da [EMPRESA] e imagino que o WhatsApp
deva lotar de mensagem de cliente perguntando [CONTEXTO de atendimento].

Muita empresa do setor perde lead porque não consegue responder todo mundo
na hora. Vocês sentem isso também?
```

### Exemplo — Organizee (documentos / processo interno)

```
Oi, [NOME]! Vi que a [EMPRESA] é do segmento [CONTEXTO] — nesse tipo de
operação costuma acumular [HIPÓTESE: NF/SPED/contratos/papelada].

Empresas parecidas têm dificuldade de achar documento na hora. Como vocês
organizam isso hoje?
```

## Três estados da informação (nunca confundir)

> Regra de ouro: **nunca transforme hipótese em fato.** Modelo completo de
> evidência (FACT / HYPOTHESIS / PAIN_CONFIRMED / INFERENCE, source e confidence)
> em `references/evidence-model.md`.

- **FATO** — confirmado (site, Reclame Aqui, portal, enriquecimento). Cita como contexto.
- **HIPÓTESE** — possível problema do contexto. Apresenta como suspeita, nunca como certeza.
- **DOR CONFIRMADA** — reconhecida pelo prospect. Base para qualificação e solução.

Se o dossiê não confirma o problema, vire OPORTUNIDADE ("melhorar X") em vez de
acusar o sistema atual.

## Personalização obrigatória

O primeiro contato **deve** ser personalizado com dados reais do enriquecimento
(segmento, nicho, cidade, dor comprovada, URL do portal do prospect como prova
de pesquisa). Não existe "mensagem única verbatim para todos os leads". Cada
lead recebe uma variação da hipótese de dor conforme o que o enriquecimento
revelou.

A única constância é o **framework** (contexto + hipótese + pergunta), não o
texto literal.

## Canais

O framework vale para todos os canais (WhatsApp, e-mail, LinkedIn). Ajuste só o
formato:

- **WhatsApp:** até ~600 chars, tom direto, deep-link `wa.me` aponta para o
  **número do prospect** (quem inicia a conversa é o vendedor).
- **E-mail:** assunto consultivo (`[Produto] — [hipótese de dor] para a [EMPRESA]`),
  corpo com contexto + hipótese + pergunta. CTA do e-mail de APRESENTAÇÃO aponta
  para o número do **Jean** (voz do prospect), nunca o contrário.
- **LinkedIn:** convite ≤200 chars (sem nome/cargo), validado por
  `scripts/validate_connection.py`; mensagem após conexão segue o mesmo framework.

## Depois da resposta

O primeiro contato só terminou quando o prospect respondeu. A partir daí, veja
`references/SALES_PLAYBOOK.md` (discovery) e `references/opportunity-state.md`
(Next Best Action). Nunca pule de "primeiro contato" para "proposta".
