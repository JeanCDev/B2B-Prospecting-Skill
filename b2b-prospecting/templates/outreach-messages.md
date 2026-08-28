# Modelos de mensagens de abordagem B2B (3 formatos)

> Produtos do Jean: **Organizee** (gestão documental / processos internos) e
> **Solanis** (automação de atendimento e processos via WhatsApp).
> Framework de primeiro contato (canônico, consulte sempre):
> `references/outbound-first-contact.md`.

> **Regra de ouro do 1º toque:** CONTEXTO + HIPÓTESE DE DOR + UMA PERGUNTA.
> Nunca apresente produto, proposta ou preço no primeiro contato. O texto é
> **personalizado por lead** (hipótese de dor baseada no enriquecimento) — não
> existe mensagem verbatim única para todos os leads.

Usar depois de mapear contatos/estratégia. Preencher os placeholders `[...]`.

## 1. WhatsApp (curto, copy-paste)

Exemplo consultivo (Solanis — atendimento):

```
Oi, [NOME]! Acompanho o movimento da [EMPRESA] e imagino que o WhatsApp deva
lotar de mensagem de cliente sobre [CONTEXTO de atendimento].

Muita empresa do setor perde lead porque não consegue responder todo mundo na
hora. Vocês sentem isso também?
```

Exemplo consultivo (Organizee — documentos):

```
Oi, [NOME]! Vi que a [EMPRESA] é do segmento [CONTEXTO] — nesse tipo de operação
costuma acumular [HIPÓTESE: NF/SPED/contratos/papelada].

Empresas parecidas têm dificuldade de achar documento na hora. Como vocês
organizam isso hoje?
```

**Deep-link wa.me** (1º toque aponta para o **prospect**):
`https://wa.me/<55DDD9numero>?text=<mensagem url-encoded>`

## 2. LinkedIn (2 partes)

### Mensagem de conexão (convite — REGRA: máx. 200 chars, SEM nome/cargo)
Validar com `scripts/validate_connection.py`.

```text
Olá, [NOME]. Acompanho o crescimento da [EMPRESA] e tenho uma ideia sobre
[hipótese de dor curta]. 10 minutos?
```

### Follow-up (após aceitar)
```
[NOME], obrigado pela conexão. Resumo: [problema do segmento] — [benefício].
Você sente isso na operação de vocês?
```

## 3. E-mail (HTML profissional)

Estrutura: assunto consultivo `[Produto] — [hipótese de dor] para a [EMPRESA]` →
contexto + hipótese + pergunta → CTA. Modelo canônico de apresentação do
Organizee: `templates/email-organizee-apresentacao-template.html`. Solanis:
`templates/template-apresentacao-solanis.html`.

- **SEM rodapé "Enviado por Hermes"/"skill b2b-prospecting"** no e-mail para
  cliente (grep deve retornar 0).
- Checagem pré-envio: `grep -c "wa.me" <html>` → 0 nos e-mails de enriquecimento,
  1 (JEAN) nos de proposta.

### ⚠️ PITFALL: direção e voz do CTA de WhatsApp
O botão do e-mail de **proposta** existe para o **prospect chamar VOCÊ** — `wa.me`
= seu número (`5547984952690`), texto na voz do prospect. No 1º toque/abordagem o
`wa.me` aponta para o **prospect**. Nunca inverter.

## 4. Indicação quente via relacionamento existente
Ver `references/contato-dono-empresas.md`. Tom de relacionamento, não de venda;
pede **ponte para o decisor**, não dado sensível.

## Dicas gerais
- **Dado real da empresa** no primeiro parágrafo mostra personalização.
- Oferecer 2 opções de resposta (conversa rápida OU proposta) reduz atrito.
- Para decisões de porte, o **LinkedIn do CEO/dono** rende mais que `contato@`.

### ⚠️ PITFALL: SEM jargão técnico / nomes de operações (para o prospect)
Falar em **benefício**, nunca em mecanismo (SOAP, REST, endpoint, operação).
**Exceto** a URL do portal/ERP do prospect, que SOBREVIVE como prova de pesquisa.
Detalhe técnico pertence ao dossiê, não à mensagem.

### ⚠️ VARIANTE AGRESSIVA (quando o Jean pedir explicitamente)
Inverter a regra acima e citar operações/endpoints descobertos como prova de
profundidade. Ver `references/multi-channel-launch.md` → "VARIANTE AGGRESSIVA".

- 📱 **Número WhatsApp do Jean (fixo): `5547984952690` (DDD 47).** Usar SEMPRE
  em deep-links wa.me de e-mails/landing/templates de proposta.
