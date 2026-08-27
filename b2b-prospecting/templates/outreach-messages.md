# Modelos de mensagens de abordagem B2B (3 formatos)

> **PRODUTO QUE O JEAN VENDE = Solanis (Orbit)** — plataforma de IA/atendimento multiagentes.
> Não é "integração genérica sob medida do zero": é a Solanis conectada ao sistema do cliente.
> Gancho principal: "inteligência artificial sob medida que devolve tempo à equipe; conecta no WhatsApp e conversa com o que vocês já usam, sem trocar de plataforma".
> Ver seção "POSICIONAMENTO DO PRODUTO" na SKILL.md para fontes e clientes reais (Positivo, Pichau, etc.).

Usar depois de mapear contatos/estratégia. Preencher os placeholders `[...]` antes de enviar.

## 1. WhatsApp (curto, copy-paste)

```
Olá, equipe [EMPRESA]! Meu nome é [SEU NOME], da [SUA EMPRESA / Twogether]. Acompanho o crescimento de vocês ([DADO IMPRESSIONANTE DA EMPRESA]) e identifiquei uma oportunidade concreta: [PROBLEMA — ex.: o atendimento no WhatsApp é manual e vocês perdem leads fora do horário].

Trabalho com a Solanis — uma plataforma de IA que conecta o atendimento direto no WhatsApp de vocês e conversa com o sistema que já usam (sem trocar de plataforma). Responde na hora, registra o lead sozinho e devolve tempo à equipe.

Podemos trocar uma ideia rápida de 15 minutos, sem compromisso? Mostro como funciona.
```


**Deep-link wa.me** (para botão clicável em e-mail/site): `https://wa.me/<55DDD9numero>?text=<mensagem url-encoded>`

## 2. LinkedIn (2 partes)

### Mensagem de conexão (convite LinkedIn — REGRA: máx. 200 caracteres, SEM nome/cargo)

**Regras (definidas pelo Jean 03/08/2026):**
- **Máximo 200 caracteres** (limite real do convite LinkedIn na web).
- **NÃO mencionar seu nome nem cargo** — ele mesmo vê no seu perfil ao receber o convite.
- Falar da empresa-alvo e do gancho ("10 minutos" / oportunidade), no máximo.
- Validar com o script `scripts/validate_connection.py` antes de usar (ver seção Dicas).

```text
Olá, [NOME]. Acompanho o crescimento da [EMPRESA] e gostaria de trocar uma ideia sobre uma oportunidade de atendimento automático no WhatsApp — algo rápido, 10 minutos. Posso enviar o contexto?
```

**Contagem de caracteres:** essa versão tem ~177 caracteres (varia com [NOME]/[EMPRESA]). Sempre rodar o validador ao personalizar.

**Variante COM link da landing (padrão 03/08, Marcelo/Viiv):** quando houver landing de proposta
genérica publicada (ex.: `https://twogetherapp.cloud/crm` — documentada em vps-static-site →
`references/landing-page-crm-b2b.md`), dá pra incluir o link na própria
mensagem de conexão — mas o link custa ~25–42+ chars do orçamento de 200, então o texto precisa ser
mais enxuto que o template padrão (cortar o detalhamento da ideia, manter só o gancho):

```text
Olá, [NOME]. Acompanho a [EMPRESA] e acredito que integrar a captação de leads do site ao WhatsApp destrava mais vendas. Veja: [LINK_LANDING]. 10 minutos?
```
(193 chars com `twogetherapp.cloud/crm` — validado; revalidar sempre com o script,
pois nome de empresa longo pode estourar: 2 das 3 versões intermediárias reprovaram em 254/204 chars).

**Técnica: encurtar a pasta do site pra caber o link** — se o link for longo demais pro limite de
200 chars, **renomear a pasta** em `/var/www/html/` (ex.: `/integrar-crm-whatsapp` → `/crm`)
em vez de cortar o texto da mensagem. Pasta curta = link curto = mais informação no convite.
Gerar também o deep-link WhatsApp equivalente (`https://wa.me/5547984952690?text=<urlencoded>`)
caso o Jean prefira mandar por zap em vez de LinkedIn.

**Mais exemplos (todos <=200 chars):**

```text
Olá, [NOME]. Vi o crescimento da [EMPRESA] e tenho uma ideia de atendimento automático no WhatsApp que pode destravar mais vendas. 10 minutos? Posso enviar o contexto.
```

```text
Olá, [NOME]. Acompanho a [EMPRESA] e acredito que a Solanis (IA de atendimento) conectada ao WhatsApp de vocês destrava mais vendas e devolve tempo à equipe. 10 minutos? Posso enviar o contexto.
```

**Variante COM link da landing (padrão 03/08, Marcelo/Viiv — agora aponta pra landing da Solanis):**
```text
Olá, [NOME]. Acompanho a [EMPRESA] e acredito que a Solanis no WhatsApp destrava mais vendas. Veja: twogetherapp.cloud/crm . 10 minutos?
```
(193 chars com `twogetherapp.cloud/crm` — validado; revalidar sempre com o script,
pois nome de empresa longo pode estourar: 2 das 3 versões intermediárias reprovaram em 254/204 chars).

**Mais exemplos (todos <=200 chars, com a Solanis no lugar de "integração genérica"):**
```text
Olá, [NOME]. Vi o crescimento da [EMPRESA] e tenho uma ideia de atendimento automático com a Solanis no WhatsApp que pode destravar mais vendas. 10 minutos? Posso enviar o contexto.
```

```text
Olá, [NOME]. Acompanho a [EMPRESA] e acredito que conectar a Solanis ao sistema de vocês via WhatsApp acelera a captação de leads. Topa uma conversa rápida?
```

```text
Olá, [NOME]. Pesquisei a [EMPRESA] e identifiquei uma oportunidade de ganhar mais vendas no WhatsApp com a Solanis, sem trocar o sistema que já usam. Seria possível uma conversa de 10 minutos?
```

### Follow-up (após aceitar a conexão)
```
[NOME], obrigado pela conexão.

Resumo do que queria mostrar: [PROBLEMA]. Como [SEU TÍTULO], posso apresentar:
• [SERVIÇO 1];
• [SERVIÇO 2];
• [SERVIÇO 3].

Mais do que vender um projeto, quero entender o dia a dia da [EMPRESA] — operação comercial, relacionamento com clientes, e onde tecnologia pode destravar resultados.

Você teria 15–20 minutos esta semana para uma conversa? Posso mandar a proposta formal por e-mail também.

Fico à disposição.
[SEU NOME] — [SEU TÍTULO]
[SEU TELEFONE / LINKEDIN]
```

## 3. E-mail (HTML profissional)

Estrutura recomendada (ver skill `email-html-patterns` para o HTML completo):
- **Assunto:** `[MODERNIZAÇÃO] [Problema] da [Empresa] — proposta e oportunidades para o Grupo`
- **Header:** gradiente com título "Proposta de Prospecção — [Empresa]"
- **Corpo:** parágrafo de abertura → problema → 3 cards de serviços (ícone + título + descrição) → valor/objetivo → CTA de reunião
- **Botão CTA:** "Chamar no WhatsApp" (verde #25D366, rounded) com deep-link wa.me — **ver pitfall de direção/voz abaixo**
- **Assinatura:** Nome / Título / 📱 telefone / ✉️ e-mail
- **SEM rodapé de geração** ⚠️ (correção do Jean 05/08/2026): o e-mail para cliente TERMINA na assinatura — **PROIBIDO** adicionar "Enviado por Hermes · skill b2b-prospecting" nem data no rodapé. Vale para HTMLs diretos E para scripts que montam HTML (ex.: `gerar_mensagens_exto.py`). Conferir antes do disparo: `grep -c "Enviado por Hermes\|Gerado por Hermes\|skill b2b-prospecting" <arquivo>.html` deve retornar 0.
- Estrutura completa validada (8+ empresas, 05/08) + ângulos de copy por perfil + checklist pré-disparo: ver `references/email-prospeccao-padrao.md`. Modelos canônicos: `~/prospeccao/emails/email_*.html` (jvf, lemans, q3, cemara, innovar, avt, scopel, setpar).

### ⚠️ PITFALL: direção e voz do botão CTA de WhatsApp (corrigido 3× pelo usuário)

O botão do e-mail de proposta existe para **o prospect chamar VOCÊ (o vendedor)** — NÃO para você contatar o prospect. Por isso:

- **Número no `wa.me` = o SEU número** (de quem quer ser contatado), não o número do prospect.
- **Texto pré-preenchido = escrito NA VOZ do prospect, pra você** (eles clicam, abre o WhatsApp DELES com a mensagem pronta pra te chamar). Ex.:
  > "Olá Jean! Recebemos sua proposta de modernização do site da ABecker e temos interesse em conhecer melhor. Você poderia nos passar mais detalhes? Podemos agendar uma conversa."
- **ERRADO** (o que gera loop de correção):
  - ❌ apontar `wa.me` pro número do prospect (abre o zap deles com o SEU pitch — eles não clicariam pra se autopromover)
  - ❌ texto na voz do vendedor ("Sou Jean... identifico uma oportunidade...") num botão que o prospect vai clicar
- **Legenda sob o botão** reforça o fluxo: "Interessados? Basta clicar e enviar a mensagem pronta — ela chega direto no meu WhatsApp."
- **Se o e-mail é só um preview pro usuário** (ex.: enviado pro próprio e-mail dele pra conferir), o botão ainda deve estar no formato final (prospect→vendedor), porque o usuário vai copiar e reenviar pro prospect. Não "inverter" o botão só porque o preview é pro usuário.

Exemplo de card de serviço:
```html
<div style="border:1px solid #e2e8f0;border-left:4px solid #1a5b8f;border-radius:8px;padding:16px 20px;background:#f8fafc;">
  <div style="font-size:15px;font-weight:700;color:#1a5b8f;margin-bottom:4px;">🎨 Redesign da landing page</div>
  <div style="font-size:14px;line-height:1.6;color:#4a5568;">Visual moderno, 100% mobile-friendly, focado em gerar contatos qualificados.</div>
</div>
```

## 4. Indicação quente via relacionamento existente (cliente/contato)

Quando o Jean **já é cliente** da empresa-alvo (ex.: comprou terreno com corretora ABecker) ou tem
um contato próximo lá dentro, pedir a **ponte para o decisor** por esse canal vale muito mais que
frio. Padrão validado 03/08/2026 (corretora Jaqueline):

- **Remetente = Jean**, abrindo com o contexto de cliente real (ex.: "Leticia e eu compramos
  aquele terreno com você") — dá credibilidade instantânea e reativa memória do contato.
- **Elogio genuíno no começo** (quebra-gelo natural, não "vendedor"). Ex.: "Você nos atendeu
  super bem na época".
- **Não pede dado sensível direto** (CPF, e-mail de diretor). Pede *indicação/ponte* — muito
  mais fácil de aceitar: "Você saberia nos indicar alguém da diretoria que decide esse tipo de coisa?"
- **Baixa pressão** + flexibilidade: "Se preferir, a gente conta com mais calma como funciona."
- Sempre oferecer uma **versão curta** (~2 frases) além da completa — o contato pode responder
  melhor a uma das duas.

Exemplo completo + versão curta:
```text
Oi, [CONTATO]! Aqui Jean — lembra? [PARCEIRO] e eu compramos [PRODUTO] com você na [EMPRESA].
Você nos atendeu super bem na época, então resolvemos falar direto com você.

Estamos com um projeto bem bacana pra apresentar pro pessoal da [EMPRESA]: [PROPOSTA — em
benefício, sem jargão]. A gente acredita que agrega muito pro time de vocês.

Você, que conhece a operação de perto, saberia nos indicar alguém da diretoria / time que decide
esse tipo de coisa? Quem melhor que você pra dar esse toque, né?

Se puder ajudar, agradecemos demais! Se preferir, a gente conta com mais calma como funciona.
```
```text
[CONTATO], tudo bem? Aqui Jean — lembra que [PARCEIRO] e eu compramos [PRODUTO] com você na
[EMPRESA]? Estamos com uma proposta [RESUMO] pra apresentar pra diretoria. Você conseguiria nos
indicar alguém do time que decide isso? Agradecemos demais!
```

> Ajuste o remetente/conteúdo pelo que o Jean passar (quem comprou, com quem, qual produto).
> Essa mensagem é de **relacionamento**, não de vendas — o tom importa mais que o pitch.

## Dicas gerais
- **Dado impressionante da empresa** no primeiro parágrafo (ex.: "59 mil lotes, presença em 3 estados") mostra que a mensagem é personalizada, não spam.
- Sempre oferecer **2 opções de resposta** (conversa rápida OU proposta por e-mail) para reduzir atrito.
- Para decisões de porte, o **LinkedIn do CEO/dono** rende mais que o e-mail institucional `contato@`.

### ⚠️ PITFALL: conteúdo das mensagens — SEM jargão técnico / nomes de operações (corrigido pelo Jean na Viiv, 02/08/2026)

Tudo que vai **para o prospect** (e-mail, WhatsApp, LinkedIn) deve falar em **benefício**, nunca em mecanismo interno:

- ❌ **NÃO** citar nomes de operações/APIs do sistema do prospect (ex.: `InsereProspect`, `ListaUnidades`, `AtualizarStatusAnaliseCredito`), nem "web service SOAP", "via REST", "endpoint", "usuário de integração".
- ✅ Traduzir para linguagem de resultado:
  - `InsereProspect` → "o contato é cadastrado automaticamente no sistema"
  - `ListaUnidades`/`ListaValoresUnidade` → "resposta na hora com disponibilidade de lotes e valores, direto do sistema de vocês"
  - `AtualizarStatusAnaliseCredito` → "andamento da análise de crédito acompanhado pelo WhatsApp"
- ✅ **Cite a URL do portal/ERP do prospect** (ex.: `vendasviiv.megaerp.online`) numa frase tipo *"Conheço o portal de vendas de vocês (...) e sei que ele já tem tudo o que precisamos para isso funcionar, sem trocar de plataforma."* O Jean pediu EXPLICITAMENTE para manter essa citação: prova que fizemos o dever de casa e dá credibilidade. Regra de ouro: a URL do sistema deles SOBREVIVE ao filtro de "sem jargão"; nomes de operações/stack NÃO sobrevivem.
- Detalhes técnicos (nomes de operações, stack, SOAP) pertencem ao **dossiê/references** (lado do agente), nunca à mensagem final.

### ⚠️ VARIANTE AGGRESSIVA (correção do Jean, case Exto 04/08) — quando pedir "agressivo"/"mostrar que fomos a fundo"
A regra acima ("sem jargão") vale para a abordagem **padrão/suave**. Quando o Jean pedir
explicitamente e-mails **agressivos com máximo de informação técnica** ("as mensagens devem ser
agressivas com foco no pós-venda e nos e-mails o máximo de informações sobre o sistema deles pra
mostrar que fomos a fundo"), **inverter**: citar nomes de operações reais, endpoints (WSDL
`?WSDL`, REST `/api/json/`), subdomínios descobertos e fatos do Reclame Aqui como prova de
profundidade. Ver `references/multi-channel-launch.md` → "VARIANTE AGGRESSIVA" para o detalhe.
- 📱 **Número WhatsApp do Jean (corrigido 04/08): `5547984952690` (DDD 47).** Usar SEMPRE este
  em deep-links wa.me dos e-mails/landing/templates. Nunca `5511...`.
