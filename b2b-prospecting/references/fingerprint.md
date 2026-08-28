# Fingerprint Técnico — Só quando houver hipótese comercial

O objetivo do outbound é conversa qualificada, não relatório técnico. A
investigação de stack só acontece quando agrega à venda.

## Gate (pergunte antes de investigar)

```
1. Existe dor comercial confirmada (ou fortemente hipotetizada)?
2. A solução depende de integração técnica com o sistema do prospect?
   (ex.: a Solanis precisa conversar com o portal/ERP existente)
```

Só se **ambas** as respostas forem "sim" (ou a dor já estiver madura), investigue:

```
REST / SOAP / ASMX / WSDL / bundles / API / portal / fornecedor
```

Caso contrário, **não investigue**. Isso reduz custo de pesquisa e evita
fingerprint irrelevante.

## Por que é condicional

- Para leads frios ou no primeiro contato → NÃO faz fingerprint técnico profundo.
  Basta o enriquecimento básico (site, contato, decisor, contexto de dor).
- A investigação de API/stack serve para **dar credibilidade no discovery** ("já
  vi que seu portal já tem tudo que precisamos") e para **estimar esforço de
  integração** — não é um entregável obrigatório de todo lead.

## Técnicas (quando aplicáveis)

As receitas detalhadas permanecem em referências específicas — consulte conforme
o caso:

- Teste de REST/SOAP/ASMX/WSDL: `references/spa-bundle-api-extraction.md`
- Provedores de portal/ERP BR: `references/portal-providers-br.md`
- Enriquecimento via CNPJ: `references/cnpj-enriquecimento-fontes.md`
- Extração de e-mail Cloudflare: `scripts/cfemail_decode.py`

## No dossiê vs na mensagem

Detalhes técnicos (nomes de operações, stack, SOAP, endpoints) pertencem ao
**dossiê/references** (lado do agente). Na mensagem ao prospect, cite no máximo
**a URL do portal/ERP** como prova de pesquisa — traduza o resto para linguagem
de resultado (ex.: "o contato é cadastrado automaticamente no sistema").
