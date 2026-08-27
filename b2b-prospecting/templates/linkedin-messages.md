# Templates de mensagens LinkedIn

Fonte única para mensagens LinkedIn: convite de conexão, follow-up/mensagem longa
e conteúdo que deve ser entregue ao Jean no Telegram quando solicitado.

## Quando usar a mensagem longa

- Lead já mapeado com pesquisa relevante.
- Página pública da empresa ou DM aberta para o decisor.
- Há uma dor comprovada e uma oportunidade concreta de integração/automação.

## Template de convite de conexão

Convite manual, com até **200 caracteres**, sem nome ou cargo do remetente.
O LinkedIn não aceita texto pré-preenchido por URL; o Jean copia e cola a mensagem.

```text
[GANCHO_ESPECÍFICO_DA_EMPRESA]. Posso compartilhar uma ideia rápida para [OPORTUNIDADE]? 10 minutos?
```

## Estrutura da mensagem longa

1. **Abertura com prova de pesquisa:** mencionar fatos públicos verificados no dossiê — tempo de mercado, associações, portfólio ou posicionamento.
2. **Dor comprovada:** descrever a reclamação ou limitação observada no portal, site ou atendimento, sem afirmar algo que não foi verificado.
3. **Solução sem jargão:** explicar o benefício para o cliente. Evitar nomes de operações e termos técnicos como SOAP, web service ou API.
4. **CTA concreto:** oferecer um diagnóstico de uma página ou uma conversa de cinco minutos com a equipe.

## Regras de conteúdo

- Não usar nomes de operações, SOAP, web service ou API na mensagem ao prospect.
- Citar a URL pública do portal da empresa uma única vez como evidência da pesquisa: `[URL_PORTAL]`.
- Não inventar reclamações, números, cargos, associações ou características técnicas.
- Usar apenas fatos confirmados no dossiê e substituir dados ausentes por uma abordagem genérica.
- Manter o texto profissional, consultivo e com foco em benefício.
- Validar o limite antes de enviar: `len(mensagem.strip()) <= 750`.

## Template de mensagem longa pronto para preencher

```text
Olá, [EMPRESA]. Acompanho [FATO_PÚBLICO_VERIFICADO] — [POSICIONAMENTO OU PROVA DE CREDIBILIDADE]. Na pesquisa da jornada de atendimento de vocês, encontrei [DOR_COMPROVADA], o que pode gerar [IMPACTO_NO_NEGÓCIO].

Vi também o portal de vocês: [URL_PORTAL]. A boa notícia é que não precisa trocar o sistema atual. Conectamos a Solanis ao WhatsApp da empresa — [BENEFÍCIO_1], [BENEFÍCIO_2] e [BENEFÍCIO_3], com resposta na hora e menos pressão para a equipe.

Posso enviar um diagnóstico de 1 página sobre [JORNADA_OU_PROCESSO]? São 5 minutos da equipe.
```

## Versão curta quando não há contexto suficiente

```text
Olá, [EMPRESA]. Encontrei uma oportunidade na jornada de atendimento de vocês: conectar o WhatsApp ao sistema atual para responder clientes, organizar solicitações e não perder leads — sem trocar de plataforma.

Posso enviar um diagnóstico de 1 página? São 5 minutos da equipe.
```

## Validação

```python
len(mensagem.strip())  # deve ser <= 750
```

## Entrega no Telegram quando solicitada

Quando o Jean pedir mensagens LinkedIn, entregar o material pronto para copiar no
Telegram seguindo `templates/bloco-contato-telegram.md`:

1. Colocar metadados fora dos blocos: empresa, cidade, URL do LinkedIn e demais links confirmados.
2. Colocar cada mensagem em seu próprio bloco de código, sem prefixos dentro do bloco.
3. Entregar, quando aplicável, nesta ordem: convite de conexão, follow-up e mensagem longa da página/DM.
4. Validar o convite com `scripts/validate_connection.py` e garantir até 200 caracteres.
5. Validar a mensagem longa e garantir até 750 caracteres.
6. Não inventar URL, dor, cargo, associação ou dado de contato.

Modelo de entrega:

**[EMPRESA]** 📍 [CIDADE/UF]
🔗 LinkedIn: [URL_LINKEDIN]

```text
[CONVITE_DE_CONEXÃO]
```

```text
[FOLLOW_UP_OU_MENSAGEM_LONGA]
```
