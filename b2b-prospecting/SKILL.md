---
name: b2b-prospecting
description: "Pesquisa de empresas-alvo para oferta de serviços (freela/prospecção B2B) — mapear decisores, descobrir se o produto que se quer melhorar é próprio ou white-label de terceiros, identificar a stack técnica e montar a estratégia de abordagem"
version: 1.4.0
author: Hermes Agent
tags: [b2b, prospeccao, vendas, outbound, leads, pesquisa-empresa, cnpj, linkedin, white-label]
triggers:
  - "quero oferecer serviço"
  - "vai atrás do contato de alguém"
  - "empresa-alvo"
  - "prospecção"
  - "prospecção de clientes"
  - "contato relevante"
  - "empresa que tem um erp / portal / sistema"
  - "oferecer meu serviço pra empresa"
---

# B2B Prospecting — Pesquisa de empresa-alvo para oferta de serviços

Como pesquisar uma empresa, mapear as pessoas certas e decidir a abordagem antes de vender um serviço (redesign de site/portal, desenvolvimento, consultoria). O objetivo é responder 3 perguntas antes de qualquer contato:

1. **Quem decide** (e quem é o gatekeeper técnico/visual)?
2. **O produto que quero melhorar é da empresa ou é white-label de terceiros?** (refere-se ao PRODUTO DO PROSPECT — ex.: portal legado white-label do fornecedor; NÃO confundir com o produto QUE O JEAN VENDE, ver abaixo)
3. **Qual é a stack real** do produto (para o pitch ser crível)?

A pergunta nº 2 é a mais crítica e a mais fácil de errar (ver `## Pitfall crítico`).

## POSICIONAMENTO DO PRODUTO QUE O JEAN VENDE — Solanis (Orbit)

**O Jean NÃO vende "integração genérica sob medida do zero". Ele vende e implementa a Solanis** — plataforma de inteligência artificial / atendimento multiagentes (produto pronto, feito com LangChain/LangGraph). Fontes: `https://solanis.ai` (site oficial do sistema) e a landing de proposta `https://twogetherapp.cloud/crm/`.

- **Produto:** "Orbit by Solanis" — plataforma multiagentes de atendimento. Vários agentes em volta do mesmo atendimento, cada um com uma função, passando o bastão.
- **Proposta de valor (usar nos textos):** "inteligência artificial sob medida para devolver tempo às pessoas"; "libere seu tempo pra fazer o que só você pode fazer".
- **Dois formatos de trabalho (copiar da Solanis):**
  1. **IA sob demanda** — o cliente traz o gargalo, a Solanis devolve um sistema que roda sozinho e conversa com o que o cliente já usa (escopo fechado, entrega por etapas). É o ângulo principal de prospecção.
  2. **Consultoria para empresas** — antes de construir, dizer o que vale a pena construir (às vezes a resposta é "nada disso"). Bom para quebrar objeção de "não sei se preciso de IA".
- **Diferencial de copy (anti-"finge entender de IA"):** o mercado está cheio de quem repete o mesmo discurso de inovação; o que diferencia é o que tem de mais humano. Usar isso para posicionar a Solanis como sob medida, não genérica.
- **Clientes reais (prova social — usar na landing e nos pitches quando fizer sentido):** Positivo, ExperienceAI, Pichau, RH Brasil, MultiPedidos, Leilões do Brasil, Prosperium, Keys Investimentos, Pingo. (Extraídos da seção `id="clientes"` do solanis.ai em 17/08/2026.)
- **Integração com WhatsApp:** a Solanis conecta o atendimento ao WhatsApp da empresa — resposta na hora, leads registrados sozinhos, sem trocar de sistema. É o gancho das campanhas de contabilidade/imobiliárias/loteadoras.
- **Link da landing de proposta:** `https://twogetherapp.cloud/crm/` (estilo Solanis, com os logos de cliente). Sempre citar nos convites LinkedIn quando houver espaço (custa ~25 chars do limite de 200).

⚠️ **NÃO confundir:** o "produto do prospect" (portal legado white-label, ERP) continua sendo o ALVO de integração — a Solanis é quem se conecta a ele. O pitch é: "a Solanis conversa com o sistema que você já tem, sem trocar de plataforma".

## POSICIONAMENTO DO PRODUTO QUE O JEAN VENDE — Organizee (Gestão de Documentos + Automação Interna)

**Além da Solanis, o Jean tem o Organizee** — SaaS de **gestão documental inteligente + automação de processos internos**. Não é atendimento; é organizar, achar e automatizar a operação interna da empresa (documentos, formulários, aprovações, workflows). Dossiê completo com preços/clientes reais em `references/organizee-produto.md`.

- **Produto:** "Organizee" — plataforma que centraliza documentos, formulários, workflows e aprovações num só lugar, com IA a favor (OCR, busca semântica, assistente que responde com base nos *seus* documentos).
- **Proposta de valor (usar nos textos):** "pare de procurar, comece a organizar"; "encontre qualquer documento em segundos, pelo que ele *significa*, não pelo nome"; "automatize o repetitivo e tenha visibilidade total".
- **Recursos-chave (copy pronta):**
  - **Gestão documental inteligente** — OCR em PDFs/imagens, resumo por IA, indexação e busca semântica (acha o doc pelo conteúdo, não pelo nome).
  - **Assistente de IA com acesso aos seus documentos** — responde sobre contratos, notas, relatórios, respeitando permissões por usuário.
  - **Formulários sem cadastro** — link público, CNPJ/CEP preenchidos automaticamente de bases oficiais; respostas organizadas num só lugar.
  - **Automação de processos (workflows visuais)** — gatilhos (formulário enviado, doc carregado, agendamento, sob demanda) → ações: e-mails/notificações, mover documentos, solicitar formulários em etapas, **pedir aprovações humanas**, webhook para sistemas externos.
  - **Aprovações com rastreabilidade** — fila de pendências, prazos, registro de quem decidiu o quê.
  - **Dashboard + auditoria completa** — histórico imutável (quem fez o quê e quando), essencial para conformidade/LGPD.
- **Diferencial vs concorrentes:** vs Drive/Dropbox ("Drive guarda, Organizee *acha*"); vs Arquivei/Doc9/Makro/Selbetti (a partir de R$ 99/mês + R$ 2.000 de implantação, sem fidelidade, ROI < 3 meses); vs papel/pastas (busca em segundos, backup automático). Modelo de precificação fechado em 24/08: 3 planos fixos (Básico 15GB/3usr/1wf R$99 · Profissional 50GB/10usr/20wf R$299 · Empresarial 250GB/50usr/wf ilimitados R$699/mês) + implantação única R$ 2.000 para todos os planos. Ver `references/organizee-produto.md`.
- **ICP natural:** PMEs e **escritórios contábeis** (SPED/XML NF), advocacias (contratos/processos), clínicas (prontuários + LGPD), imobiliárias/loteadoras (contratos/matrículas), e qualquer PME que use Drive "de qualquer jeito" ou ainda tenha papel.
- **Isolamento total de dados entre empresas** + controle de acesso por função (admin, gestor, operador, somente leitura) — vende bem para setores regulados.

## DECISÃO DE PRODUTO NA PROSPECÇÃO — Solanis vs Organizee

O Jean agora oferece **dois produtos**. Antes de escrever qualquer mensagem, o Hermes deve **classificar a empresa-alvo e escolher o produto (ou os dois)**. Regra geral:

- **Solanis** = foco em **COMUNICAÇÃO EXTERNA / ATENDIMENTO** (WhatsApp, leads, SAC, pós-venda, automação de resposta ao cliente). Vende para quem tem volume de contato com cliente e quer responder na hora / qualificar leads / automatizar atendimento.
- **Organizee** = foco em **ORGANIZAÇÃO E PROCESSO INTERNO** (documentos espalhados, aprovações por e-mail, formulários no papel, falta de visibilidade da operação). Vende para quem lida com **muitos documentos** e processos manuais internos.

### Matriz de decisão por tipo de empresa

| Tipo de empresa | Produto prioritário | Por quê |
|---|---|---|
| Escritório de contabilidade | **Organizee** (+ Solanis p/ atendimento) | SPED/XML/NF, documentos fiscais, aprovações; Organizee resolve a bagunça interna; Solanis automatiza dúvidas de clientes no WhatsApp |
| Advocacia | **Organizee** | contratos, processos, petições — busca semântica + auditoria + LGPD |
| Clínica / saúde | **Organizee** | prontuários, consentimentos, LGPD, acesso por função |
| Imobiliária / loteadora | **Solanis** (atendimento) **+ Organizee** (contratos/matrículas) | Solanis qualifica lead no WhatsApp; Organizee organiza contratos e aprovações |
| Varejo / e-commerce | **Solanis** | atendimento, pós-venda, leads — volume de cliente |
| Indústria / serviços B2B | **Solanis** (pós-venda/SAC) ou **Organizee** (se muita documentação) | depende do gargalo: cliente externo vs papelada interna |
| PME genérica "bagunçada" | **Organizee** | documentos espalhados, formulários no papel, aprovações por e-mail |
| Construtora / incorporadora | **Solanis** (pré/pós-venda) **+ Organizee** (documentos de obra/contrato) | ambos; decidir pelo gargalo relatado |

### Sinais no dossiê que indicam Organizee
- Empresa de contabilidade/advocacia/clínica/imobiliária.
- Reclame Aqui ou site mostrando "documento perdido", "processo lento", "sem resposta sobre protocolo".
- Portal legado white-label com área de documentos do cliente (ex.: portal de contabilidade com NF/sped).
- Dossiê aponta "usam Drive/pastas de qualquer jeito" ou "ainda têm papel".

### Sinais que indicam Solanis
- Volume alto de contato com cliente (vendas, SAC, pós-venda).
- Já têm automação na ponta vendas mas pós-venda manual (reposicionar p/ pós-venda data-driven).
- Querem "IA", "chat", "WhatsApp", "atendimento".

### Regra de entrega
- Sempre declarar no dossiê e na mensagem **qual produto** está sendo oferecido e **por quê** (a dor mapeada).
- Se a empresa encaixa nos DOIS (ex.: contabilidade), a mensagem pode levar Organizee como carro-chefe e citar Solanis como complemento — ou vice-versa, conforme o gargalo que o dossiê revelar. Nunca oferecer os dois de forma genérica; escolher o ângulo principal.
- Ao gerar as 3 mensagens (WhatsApp/LinkedIn/E-mail), usar a **copy do produto escolhido** (ver `references/organizee-produto.md` para Organizee ou a seção Solanis acima).

### PITFALL — manter corpo da SKILL.md e references/ sincronizados ao adicionar produto
Quando o portfólio do Jean cresce (mais de um produto vendido), **NÃO basta** criar/atualizar o `references/<produto>.md`: é obrigatório também (1) inserir a seção de posicionamento no **corpo da SKILL.md** (bloco `## POSICIONAMENTO DO PRODUTO QUE O JEAN VENDE — <Produto>`) e (2) atualizar a **matriz de decisão** nesta seção. Caso contrário a skill continua agindo como se houvesse um único produto. Isso já aconteceu com o **Organizee**: o `references/organizee-produto.md` existia desde 06/08 com preços/clientes reais, mas o corpo da SKILL.md ainda dizia "o Jean NÃO vende... ele vende e implementa a Solanis" e não mencionava o segundo produto nem a escolha entre eles — só foi corrigido em 23/08. Regra: toda vez que um novo produto entrar no portfólio, tocar os **TRÊS** pontos (reference + posicionamento no corpo + matriz de decisão).

## Processo (ordem recomendada)

### 1. Identificar a empresa e a razão social
- `web_search` com `"<nome> <cidade> contato"` e `"<nome> CNPJ"`.
- O site oficial quase sempre tem página **Contato** com e-mail/telefones/whatsapp reais e o endereço da sede.
- Se a empresa tem CNPJ, a razão social pode diferir do nome fantasia — anotar as duas.

### 2. Descobrir quem decide
- **LinkedIn** — buscar `"<cargo> <empresa>"` e `"<empresa> sobre"` para achar perfis de decisores.
- **Abordagem LinkedIn = MANUAL pelo Jean (regra fixa, corrigida pelo Jean em 05/08):** NUNCA agendar conexão automática nem "conectar em nome do Jean". O papel do Hermes é entregar ao Jean o **link do perfil + a mensagem de convite** (≤200 chars, sem nome/cargo — regra da skill) para ELE copiar e conectar manualmente. Quando o Jean pedir "agenda o LinkedIn", o entregável é o material pronto pra copiar (perfis + mensagem), não uma ação automática. Encontrar o perfil correto: buscar `"<nome> <empresa> LinkedIn"` e validar o cargo na descrição do snippet (homônimos existem — ex.: Roberto Matos tem R&D Manager da ScottsMiracle-Gro; o da Exto é "CEO e Diretor de Incorporações").
- **Site institucional** — página "Quem somos", "Equipe", "Contato" ou "Sobre".
- **CNPJ** — consultar ReceitaWS (API gratuita) para sócios e administradores.
- **Diretórios de CNPJ via web_search** (técnica de maior rendimento, validada no case Viiv): buscar `"<empresa> CNPJ"` e abrir snippets de `cnpj.biz`, `econodata.com.br`, `cnpja.com`, `mestregeo.com.br` — eles listam o **quadro completo** (Presidente, Diretor, Conselheiro de Administração) logo no snippet. Ex.: `cnpj.biz/<cnpj>` mostrou "Tulio Soubhia Ribeiro - Presidente; Caio Fernandes Dias - Conselheiro...".
- **Checar grupo/holding:** empresas médias/grandes costumam ser coligadas a um grupo (ex.: Viiv → Grupo Cerradinho). Buscar `"<empresa> Grupo"` / `"coligada"` — o CEO/dono vem da holding e a porta de entrada é outra.
- **E-mails de diretores nos diretórios:** `cnpja.com` e `mestregeo.com.br` às vezes expõem o **e-mail corporativo de sócios/diretores** (ex.: `mariley.tonarqui@viivempreendimentos.com.br`). Com UM e-mail conhecido, inferir o **formato** `nome.sobrenome@dominio.com.br` e aplicar a qualquer funcionário mapeado.
  - ⚠️ **PITFALL (case Exto):** a amostra pode ser de **corretor/terceiro** com padrão DIFERENTE do corporativo — na Exto convivem `nome@dominio` (funcionários) e `nome.sobrenome@dominio` (corretores). **Verifique o cargo/função de quem originou o padrão** antes de extrapolar, e separe no dossiê: e-mails **CONFIRMADOS** (com fonte) vs **INFERIDOS** (não usar em campanha). Playbook completo de captura: `references/email-harvesting.md` + decoder `scripts/cfemail_decode.py`.
- **LinkedIn do dono/sócio — técnica validada (24/08, FS Contadores):** quando o lead pede a apresentação e você tem o domínio da empresa (ex.: `rostcontadores.com.br` → FS Contadores), buscar `"<empresa>" ("CEO" OR "dono" OR "sócio") LinkedIn` OU o nome que aparece no site. No caso FS, o dono **Roberto Staloch** (CEO da FS Contadores desde jan/2022) foi achado via `web_search "FS Contadores Joinville Roberto"` → `br.linkedin.com/in/roberto-staloch-02333253`. **Sempre registrar o LinkedIn do dono no pipeline como canal adicional** (além do WA/e-mail) e entregar o link de perfil pro Jean conectar manualmente (regra: LinkedIn é manual pelo Jean — nunca conectar automático).
- **PITFALL — número de telefone que NÃO é WhatsApp (24/08, AM Centro Contábil):** o prospect pode dar/ter um número que parece celular mas é **telefone fixo** (ex.: (47)3433-0561 da AM Centro). Antes de gerar `wa.me/<numero>`, **confirmar se o número aceita WhatsApp** — se não, o canal válido é **e-mail ou ligação**, e o `wa.me` não funciona. Corrigir o campo `canal` do pipeline logo que o Jean reportar "não tem WhatsApp pra esse número". Não gerar link wa.me para número não-WA.
- **Rankear os alvos:** CEO/dono primeiro; depois executivos de Finanças/Novos Negócios (abertos a tecnologia); o responsável de Marketing/site é a **melhor porta de entrada técnica** (entende o valor da integração); Central de Vendas por último como canal de resposta direto.

### 3. Descobrir se o produto é próprio ou white-label
- **White-label** = produto de terceiros com marca do cliente (ex.: portal de clientes de um ERP).
- **Próprio** = desenvolvido internamente pelo cliente.
- Pistas de white-label:
  - Login com `integra.mega`, `homepay.senior`, etc.
  - URL do portal difere do domínio principal (ex.: `portal.empresa.com.br` vs `empresa.com.br`).
  - Rodapé do portal menciona o fornecedor (ex.: "Powered by Senior", "Mega ERP").
- Pistas de próprio:
  - Domínio principal hospeda o produto diretamente.
  - URL tem path customizado sem indícios de plataforma third-party.
  - O fornecedor não aparece em nenhum lugar visível.

### 4. Fingerprint técnico do site
- **Testar endpoints REST** no host do produto (todos os caminhos comuns):
  ```bash
  for p in "/api" "/api/" "/swagger" "/swagger/index.html" "/v1" "/rest" "/Service" "/api/Login"; do
    echo "$p -> $(curl -s -o /dev/null -w '%{http_code}' -m 10 "https://HOST$p")"
  done
  ```
  404 em tudo = sem REST público. Se aparecer swagger/OpenAPI, é caminho viável.
- **Testar TAMBÉM SOAP/ASMX antes de concluir "sem API"** — ERPs white-label (ex.: Mega/Senior, produto Vimob) costumam expor SOAP mesmo sem REST:
  ```bash
  for p in "/wsportalvendas/WsPortalVendas.asmx" "/servico.asmx" "/Service.asmx" "/WebService.asmx" "/Servicos.asmx" "/servico.svc"; do
    echo "$p -> $(curl -s -o /dev/null -w '%{http_code}' -m 12 "https://HOST$p")"
  done
  ```
  - **HTTP 200 no `.asmx`** = serviço exposto → baixar o WSDL (`?WSDL`) e listar operações:
    `curl -s "https://HOST/path/WsPortalVendas.asmx?WSDL" | grep -oE 'wsdl:operation name="[^"]+"'`
  - **HTTP 302 para `/Erro404.aspx`** = endpoint inexistente (a página de erro customizada redireciona) — NÃO é "serviço existe".
  - **Teste real de consumo** com credencial inválida: se responder `soap:Fault` ("Não foi possível dar continuidade a autenticação / verificar login/senha"), o serviço **processa chamadas externas** e só falta credencial válida → integração é VIÁVEL.
  - Credencial: geralmente a própria empresa cadastra um "usuário de integração" no admin do produto (ex.: Vimob → Cadastros/Usuários de Integração), sem ticket ao fornecedor — bom argumento de venda. Ver `references/viiv-case.md`.
- **Veja o que o login faz**: WebForms puro (`__VIEWSTATE`, `__EVENTVALIDATION`, captcha, postback) = frontend server-rendered, sem API de consumo por fora.
- **Distinção crítica**: APIs documentadas do fornecedor podem ser *internas* (integração entre módulos do próprio ERP — ex.: webhooks de boleto/banking, login `integra.mega` para integrações back-end) e NÃO servirem para um frontend externo ler dados de clientes. "Tem API" ≠ "API consumível por terceiros".
- **Cheque se o fornecedor já tem app mobile oficial** (ex.: Senior tem o **Homepay** para o Portal de Clientes MEGA). Se tem, o problema "mobile" já tem resposta do fabricante — seu pitch de portal próprio perde força, a menos que o app seja ruim/limitado.
- **Site da empresa fora do ar / DNS quebrado → NÃO desista, use Wayback**: CDX `http://web.archive.org/cdx/search/cdx?url=<dominio>/*&fl=timestamp,original,statuscode` lista capturas; baixe o HTML **cru** com `https://web.archive.org/web/<ts>id_/<url>` (sufixo `id_` = sem toolbar do archive) e faça grep por links/iframes/form-actions do portal. Em 2026 o `deltaville.com.br` tinha DNS dos nameservers caído (SERVFAIL) — o portal Sienge foi recuperado assim e o achado ainda vale como prova (site fora do ar = dor de TI). Ver `references/portal-providers-br.md`.
- **A `action` do form de login revela o provedor**: `autentica_contato_mega.php` → Multidados + ERP Mega; `autentica-codnome` → app Firebase. Nome de endpoint `*_Mega*` no WSDL = integração ERP Mega, NÃO portal `*.megaerp.online`. **Em SPA, baixe o bundle** (`main.<hash>.js`) e `grep -oE 'https?://[^"]+'` → acha a URL da API backend (ex.: `app.gestaotop.com.br/api/index.php`); retorno `401 "Token not found"` prova que a API existe (autenticada). Portais **duplos** são comuns (portal cliente de um fornecedor + portal parcerias/corretor de outro — ex.: Exto = Multidados + Anapro); mapeie os dois, o legado vira ângulo.
- **Mapear a API real de uma SPA sem auth:** quando o `curl` no site devolve só `<div id="root">`, a API está no bundle JS. Receita completa (baixar bundle, grepar baseURL e `/api/`, nomes de recurso concatenados, features/stack, healthcheck, decodar JWT, PITFALL de token curto de ~2min + refresh via cookie httpOnly) em `references/spa-bundle-api-extraction.md` — técnica validada em 24/08/2026 mapeando o próprio Organizee (`organizee-v2.up.railway.app`).

**Resultado muda o pitch:** landing page do cliente (domínio próprio) continua 100% livre (🟢); redesign da tela de produto de terceiro só via fornecedor (🟡); portal próprio integrado só se houver API pública de consumo — REST **ou SOAP/ASMX** (🔴 se não houver nenhuma; ⚠️ não conclua 🔴 por falta de REST, cheque SOAP primeiro).

### 5. Montar a estratégia de abordagem
- Se **🟢 (próprio)**: pitch de redesign/modernização direto.
- Se **🟡 (white-label, redesign via fornecedor)**: pitch de melhorar a experiência dentro das limitações do fornecedor, ou proposta de portal próprio integrado (se houver API).
- Se **🔴 (white-label, sem API)**: pitch de portal próprio integrado via API do fornecedor (se houver REST público) ou proposta de frontend externo que complemente o produto.

### 6. Encontrar canais de contato oficiais
- E-mail institucional (página Contato do site).
- **Página `/canais-de-atendimento/` (ou similar) — mina de e-mails setoriais**: empresas médias/grandes
  costumam listar **e-mails por departamento** (ex.: Viiv 03/08: `contato@`, `vendas@`, `nfcompras@`,
  `engenharia@`), cada um com telefone/WhatsApp próprio. Conferir também se há **ouvidoria** —
  o link de ouvidoria (ex.: `contatoseguro.com.br/grupocerradinho`) revela a **controladora/holding**
  (porta de entrada para escalar a prospecção em cascata). Anotar os **dois domínios** se o
  corporativo (`nome.sobrenome@empresa.com.br`) diferir do setorial (`vendas@empresa.com.br`).
- WhatsApp (se listado no site).
- LinkedIn (mensagem direta ao decisor).
- Telefone fixo (pode ser útil para prospecção B2B).

### 7. Montar o dossiê
- Usar o template `templates/dossie-template.md` para documentar tudo.
- Incluir: razão social, CNPJ, site, stack técnica, decisores, canais, análise white-label, estratégia de pitch.
- **Quando o Jean pedir "manda o dossiê por e-mail"** (padrão 03/08/2026: Exto/Constroi): gerar **HTML formatado** em `~/prospeccao/emails/hermes-dossie-<empresa>.html` e enviar via `send_email.py --from hermes --para jeangames15@gmail.com --html <arquivo>`. Estrutura do e-mail de dossiê (reusável):
  - Header gradiente com cor por status (QUENTE = vermelho/bordeaux, ex. `#b31217`; outros tons por empresa) + badge "🔴 QUENTE · dados verificados ao vivo DD/MM".
  - Seção 1 identificação em tabela (CNPJ, porte, cidade) com domínio clicável.
  - Seção 2 decisores em tabela com **links clicáveis dos perfis LinkedIn** + formato de e-mail inferido em `<code>`.
  - Seção 3 canais (tel, WhatsApp, e-mail, LinkedIn, Reclame Aqui — tudo link clicável quando existir).
  - Seção 4 fingerprint técnico (portal white-label + fornecedor com link) + seção 4b APIs expostas com **links diretos WSDL/Swagger** e badges ✅.
  - Seção 5 análise + **caixa de pitch** destacada (`background:#fef2f2` quente / `#eff6ff` neutro).
  - Rodapé: "Gerado por Hermes · skill b2b-prospecting · data".
  - Enviar **1 e-mail por dossiê** (não juntar empresas). Remetente `hermes@` (é automação interna de entrega, não proposta comercial — regra: proposta/responder proposta = `jean@`, automação = `hermes@`).

### 8. Redigir as mensagens de abordagem (3 formatos)

### REGRA — PRIMEIRO TOQUE É CONSULTIVO, NÃO É PITCH (correção do Jean, 24/08)
Nunca chegar com os dois pés: não abrir a mensagem já jogando solução + preço + lista de recursos. Isso afasta o prospect (cheira a vendendor de porta fria). O objetivo do **PRIMEIRO toque** é só:
1. Quebrar o gelo mostrando que entendemos o tipo de operação dele (ex.: contabilidade lida com NF/SPED/papel).
2. Fazer **UMA pergunta aberta** sobre como ele resolve isso hoje (descobrir a DOR real, não assumir).
3. Descobrir **QUAL setor/pessoa internamente é a porta certa** (fiscal? RH? o sócio? o responsável por processo?) — o Jean reforçou isso explicitamente: "chegar vendendo direto afasta os caras". Vender direto no primeiro contato mata a conversa.
4. Só **DEPOIS** de ouvir a resposta é que se tailoriza o pitch (Organizee vs Solanis) e se fala de preço/implantação.

- **Aplicável a TODOS os produtos** (Solanis e Organizee) e a **TODOS os canais** (WhatsApp, LinkedIn, e-mail).
- O primeiro texto **NÃO tem**: tabela de preços, "R$ 2.000 de implantação", lista de 6 recursos. Tem no máximo 1 gatilho de contexto + 1 pergunta + descoberta de setor.
- Exemplo (contabilidade, Organizee): *"Oi! Sou o Jean, da Twogether. Trabalho com organização de documentos e processos pra contabilidades — NF, SPED, aprovações. Queria entender como vocês lidam com isso hoje, se é um pepino ou se já tá sob controle. Tem alguém aí que cuida dessa parte?"* → espera resposta → qualifica → encaminha ao setor certo → só então manda proposta.
  ⚠️ **TEXTO DE ENVIO:** o exemplo acima ilustra o PRINCÍPIO (descobrir o setor, não vender). O TEXTO LITERAL a ser enviado no 1º toque é a **Mensagem de REDIRECIONAMENTO** (bloco abaixo) — use-a **verbatim**, não essa variação. Definido pelo Jean em 26/08/2026: o redirecionamento É a mensagem de 1º toque para todas as abordagens.
- Fluxo recomendado por lead: **(1) mensagem consultiva → (2) ouvir/qualificar → (3) identificar setor → (4) pitch tailorizado → (5) proposta**. Não pule de (1) pra (5).
- **Mensagem de REDIRECIONAMENTO ao setor comercial/compras — ESTA É A MENSAGEM DE 1º TOQUE PARA TODAS AS ABORDAGENS INICIAIS (WhatsApp):** o Jean definiu em 26/08/2026 que este texto É o 1º contato literal, não só pós-triagem. Usar **verbatim**, copiável, sem inventar variação:
  ```
  Oi! Obrigado pelo retorno. Vocês tem um setor comercial ou de compras? Poderia me passar o contato ou transferir pra esse setor ou posso tratar direto com você?
  ```
  ⚠️ **PITFALL — NÃO customize o 1º toque (erro do agente em 26/08):** o agente gerou 4 mensagens de 1º toque COM COPY PRÓPRIA em vez de usar este texto canônico. O Jean rejeitou: "tu não atualizou a skill... é pra ser essa mensagem pra todas as abordagens iniciais". **Regra rígida (TRAVADA):** para todo 1º toque no WhatsApp — e equivalente nos outros canais — copie o texto acima **verbatim, SEM exceção**. O agente NÃO inventa, adapta nem personaliza por nicho. Só troca o link wa.me pelo número do prospect. O 1º toque NUNCA é customizado. Se o Jean pedir customização explícita, ele diz; o default é o canônico. **Fluxo travado:** (1) 1º toque = canônico verbatim; (2) após o retorno, o Jean pede a MENSAGEM DE APRESENTAÇÃO DO PRODUTO → usar `references/mensagem-apresentacao-produto.md`; (3) o pitch NUNCA cita a implantação de R$ 2.000; (4) não pular etapas: 1º toque → ouvir → identificar setor → pitch → proposta. O princípio "1º toque é consultivo" é SATISFEITO por este texto: não vende nada, só descobre o setor responsável.

- **PITCH DE PRODUTO (Organizee) — pós-qualificação, falando DIRETO com o decisor:** depois de qualificar e chegar na pessoa certa (ou após o redirecionamento acima), a mensagem deixa de ser consultiva e vira pitch direto. Regras do Jean (25/08): (1) **NÃO se apresentar** (nada de "sou o Jean" / "da Twogether"); (2) **citar o produto direto** ("Trabalho com a Organizee, ..."); (3) **NÃO deixar aberto/vago** — ser específico sobre o que é e o gancho de preço; (4) **diferencial de preço na mensagem** ("a partir de R$ 99/mês, sem fidelidade, bem mais em conta que os GEDs tradicionais"); (5) **incluir o link da landing** com quebra de linha e frase "Se quiser saber mais: <link>". Modelo canônico (WhatsApp):
  ```
  Trabalho com a Organizee, gestão documental com busca inteligente e auditoria completa — NF, SPED, contratos, tudo num só lugar, a partir de R$ 99/mês e sem fidelidade. Bem mais em conta que os GEDs tradicionais.

  Se quiser saber mais: https://twogetherapp.cloud/organizee/
  ```
  ⚠️ Neste pitch NÃO citar a implantação de R$ 2.000 (regra do 1º toque estendida ao pitch direto — o preço de setup só em follow-up/proposta). Não mencionar Twogether nem nome do vendedor. Distingue do 1º toque consultivo: aquele TEM pergunta/quebra-gelo e pode só plantar o gancho de preço; o pitch direto É uma afirmação fechada + link, sem pergunta.

- **Mensagem de PITCH padrão (WhatsApp, pós-redirecionamento ao setor comercial/compras):** após usar a mensagem de redirecionamento (acima) e cair na pessoa certa, esta é a mensagem canônica a partir de agora (sem se apresentar, sem citar Twogether, com link da landing e diferencial de preço — NÃO cita a implantação de R$ 2.000). **Fechamento padrão (decisão Jean 26/08):** TODAS as cópias terminam com "Vocês já usam alguma solução dessas?" + "Se tiverem interesse, podemos marcar uma reunião pra apresentar a plataforma." (na mensagem COMBO, UMA pergunta única + "podemos marcar uma reunião pra apresentar as duas plataformas" — NÃO repetir a pergunta por produto). Ver template completo em `references/mensagem-apresentacao-produto.md`.
  ```text
  Trabalho com a Organizee, nosso sistema de gestão documental com busca inteligente e auditoria completa — NF, SPED, contratos, tudo num só lugar, a partir de R$ 99/mês e sem fidelidade. Bem mais em conta que os GEDs tradicionais.

  Vocês já usam alguma solução dessas?
  Se tiverem interesse, podemos marcar uma reunião pra apresentar a plataforma.
  Saiba mais: https://twogetherapp.cloud/organizee/
  ```
  Usar tal qual nos próximos leads (Organizee) após o redirecionamento ao setor comercial/compras.

- **Mensagem de PITCH padrão (WhatsApp, pós-redirecionamento — SOLANIS):** mesmo padrão de estrutura acima (fala direto do produto, sem se apresentar, sem Twogether, com link), mas **focada SÓ no produto — sem diferencial de preço nem valor** (o modelo Solanis é "IA sob demanda"/consultoria e o Jean quer o pitch limpo de produto). Landing da Solanis: `https://twogetherapp.cloud/crm/`.
  ```text
  Trabalho com a Solanis, nossa plataforma de atendimento multiagentes que responde no WhatsApp, qualifica leads e organiza o pós-venda — tudo integrado ao que você já usa, sem trocar de sistema. Empresas como Positivo, Pichau e ExperienceAI já usam.

  Vocês já usam alguma solução dessas?
  Se tiverem interesse, podemos marcar uma reunião pra apresentar a plataforma.
  Saiba mais: https://twogetherapp.cloud/crm/
  ```
  Usar tal qual nos próximos leads (Solanis) após o redirecionamento ao setor comercial/compras. O fechamento padrão (pergunta + marcar reunião) vale para todas as cópias — ver `references/mensagem-apresentacao-produto.md`.

 - **Materiais de PRIMEIRO TOQUE (e-mail de apresentação + landing page) NÃO citam a taxa de impl[REDACTED]** — ver PITFALL abaixo.

### PITFALL — NÃO citar a taxa de implantação (R$ 2.000) em material de PRIMEIRO TOQUE (decisão Jean 24/08)
A **implantação fixa de R$ 2.000** (válida para todos os planos do Organizee) **NÃO aparece** no e-mail de apresentação nem na landing page. Esses materiais citam SÓ a **mensalidade a partir de R$ 99/mês, sem fidelidade**, como diferencial vs GEDs tradicionais (que cobram implantação cara e opaca). A implantação é tratada num **follow-up / conversa posterior**, nunca no primeiro contato. Motivo: o primeiro toque é consultivo (acima) — jogar preço de setup no e-mail de apresentação é "chegar vendendo" e afasta. Templates que seguem essa regra: `references/email-organizee-apresentacao-template.html` e a landing `https://twogetherapp.cloud/organizee/`. Se o Jean pedir para "mostrar os preços completos", isso vai num follow-up ou proposta à parte, não no material de apresentação.

- **TEMPLATE DE ASSUNTO (e-mail de apresentação do Organizee — decisão Jean 27/08):** usar sempre o padrão consultivo (nada de "PROMOÇÃO!!" nem subject spam). Formato canônico:
  ```
  Organizee — gestão documental para a [EMPRESA]
  ```
  Substituir `[EMPRESA]` pelo nome do prospect (ex.: `Organizee — gestão documental para a RN Contabilidade`). Aplicar em todos os disparos de apresentação do Organizee; para Solanis usar o equivalente (`Solanis — atendimento no WhatsApp para a [EMPRESA]`). Nunca enviar apresentação com assunto genérico/vazio.

- **CORPO DO E-MAIL — USAR O TEMPLATE CANÔNICO, NÃO IMPROVISAR (correção Jean 27/08):** ao gerar e-mail de apresentação/pitch, **NÃO crie um HTML genérico do zero** (header simples + 1 parágrafo solto + CTA). Use o template oficial `references/email-organizee-apresentacao-template.html` (padrão FS Contadores: header gradiente Twogether → bloco âmbar "custo das ferramentas GED hoje" → bloco verde "nosso diferencial R$ 99/mês sem fidelidade" → parágrafo "como funciona" → CTA WhatsApp). O Jean rejeitou explicitamente um e-mail simplório ("ficou péssimo") e mandou usar o template existente. **Personalize** o parágrafo de abertura com dados reais da empresa (anos de mercado, nicho, cidade, nº de clientes, parcerias tipo Conta Azul) pra mostrar que sabemos quem eles são — mas **mantenha a estrutura de blocos do template**. CTA sempre aponta pro **número do JEAN** (`5547984952690`) na voz do prospect. Validação pré-envio: `grep -c "wa.me" <html>` → 0 nos e-mails de enriquecimento, 1 (JEAN) nos de proposta; `grep -ci sulanis` → 0.

- **DESCOBRIR WHATSAPP DO PROSPECT (workflow 27/08):** quando o pipeline não tem WA, `web_search "<empresa> whatsapp contato"` quase sempre acha (site oficial, bio do Instagram, cnpj.biz, Facebook). Validar o número com `curl -s -o /dev/null -w '%{http_code}' https://wa.me/55DDDnumero` → **HTTP 302 = número ativo no WhatsApp**; qualquer outro código = inválido. ⚠️ Número de 10 dígitos (fixo com 8 locais, ex.: (81) 4101-7123) PODE ter WA ativo (fixo-com-WA) — o 302 confirma; não descartar só por ser 10 dígitos. Atualizar o campo `canal` do pipeline com o `wa.me` encontrado e marcar "sem WA" nos que só têm fixo/e-mail. (Isto é achar o NÚMERO; para detectar se o prospect JÁ TEM automação de WhatsApp, ver `references/investigar-automacao-whatsapp.md`.)

- **ATUALIZAR STATUS DO PIPELINE APÓS ENVIAR (pitfall 27/08):** depois de mandar 1º toque ou pitch, o `status` da linha NÃO deve ficar `mapeado`. Subir para `contato` (1º toque) ou `proposta_enviada` (pitch) e registrar a ação em `observacoes`. Nesta sessão 8 leads já abordados ficaram como `mapeado` e tiveram que ser corrigidos para `aguardando` depois — evitar esse descompasso mantendo o pipeline espelhando a realidade do funil.

Depois de mapear contatos e estratégia, entregue as mensagens prontas **nos 3 formatos que o usuário usa** (ver `templates/outreach-messages.md`):

1. **WhatsApp** — pode ser **mais detalhado** (sem a limitação de 200 chars do convite de conexão LinkedIn): use até ~600 chars com prova de pesquisa (anos de mercado, associações, dor comprovada no RA/portal) + solução + CTA, igual ao padrão da mensagem de página da empresa. Gerar também o **deep-link wa.me** para o número do alvo:
   ```text
   https://wa.me/<55DDD9numero>?text=<mensagem url-encoded>
   ```
   (número no formato internacional: 55 + DDD + 9 + número, sem espaços). Para o **aviso ao Jean**, o script imprime a mensagem pronta + o link wa.me direto.
2. **LinkedIn** — em **3 formatos** (entregar os 3):
   - **(a) Convite de conexão** — **REGRA FIXA (Jean 03/08): máx. 200 caracteres, SEM citar seu nome nem cargo** (a pessoa vê o perfil dela; nome/cargo ocupam caracteres preciosos e parecem "cold pitch") — falar só da empresa-alvo + gancho "10 minutos". Para o CEO/dono, o LinkedIn é mais eficaz que o e-mail institucional. **Sempre validar com `scripts/validate_connection.py`** (conta e rejeita se passar de 200).
   - **(b) Follow-up completo** — para enviar depois que ele aceitar.
   - **(c) Mensagem de PÁGINA DA EMPRESA (até 750 chars)** — formato expandido para a página/perfil da empresa quando o dossiê tem contexto rico (anos de mercado, associações, QSA família, dor comprovada no RA/portal). Usa os dados do dossiê como prova de pesquisa + solução sem jargão + CTA concreto (diagnóstico de 1p). **Validar `len() <= 750` antes de salvar.** Exemplo trabalhado e regras de conteúdo (Jean: sem jargão técnico, mas SEMPRE citar a URL do portal como prova) em `references/linkedin-company-page-message.md`. Esta é a versão que o Jean pediu em 07/08 para a Scopel — substitui o gancho curto quando há material de peso.
3. **E-mail** — HTML profissional (ver `email-html-patterns`): header com gradiente, 3 cards de serviços com ícones, **botão CTA de WhatsApp** (deep-link wa.me) e bloco de assinatura (nome, título, tel, e-mail). Para enviar direto pela API do Gmail, usar o token OAuth já configurado do Hermes (ver `email-html-patterns/scripts/send_html_email.py`).
   - ⚠️ **Direção/voz do CTA de WhatsApp** (corrigido 3×): o botão é pra o **prospect te chamar** → `wa.me` aponta pro **SEU** número e o texto vem **na voz do prospect pra você** (ex.: "Olá [Seu Nome]! Recebemos sua proposta... Podemos agendar uma conversa?"). NUNCA aponte pro número do prospect nem escreva o texto na voz do vendedor (detalhe em `templates/outreach-messages.md`).
   - ⚠️ **DIREÇÃO DO `wa.me` POR ARTEFATO (matriz canônica — corrigida 13/08 após 2 rejeições do Jean; a versão anterior desta seção estava INVERTIDA, confira antes de copiar):**
     | Artefato | Destinatário | `wa.me` aponta para | Texto / voz |
     |---|---|---|---|
     | **E-mail de PROPOSTA** (`email-*.html`, `jean@`) | o **PROSPECT** | **número do JEAN** (`5547984952690`) | voz do prospect chamando o Jean (ex.: "Olá Jean! Vi sua proposta...") |
     | **E-mail de ENRIQUECIMENTO** (`enviar_enriquecimento_email.py`, `hermes@`) | só o **JEAN** | **NENHUM** — número do prospect como **TEXTO PURO**, sem link | — (é resumo de leitura interna) |
     | **Lembretes `revisar_*.sh`** (`no_agent`, pro Jean) | o **JEAN** (clica p/ agir) | **número do PROSPECT** | — (Jean inicia a conversa no próprio zap) |
     - **Por que (lógica que evita reverter):** o e-mail de enriquecimento é ENTREGA INTERNA — o Jean só LÊ os dados, não tem CTA; mostrar o número do prospect como texto serve pra leitura. O `revisar_*.sh` é lembrete de AÇÃO — o link deve abrir a conversa com o **prospect** no WhatsApp do Jean (ele clica e já manda a mensagem). SÓ o e-mail de PROPOSTA aponta pro Jean (pra o prospect te chamar). Nunca coloque `wa.me/5547984952690` num artefato que o Jean recebe pra ler/agir — ele abriria conversa com ele mesmo.
     - **Verificação obrigatória por artefato:**
       - Proposta: `grep -oE "wa\.me/[0-9]+" email-X.html | grep -v "5547984952690"` → **VAZIO** (só pode haver o número do Jean).
       - Enriquecimento: `grep -c "wa.me" enriquecimento-X.html` → **0** (nenhum link).
       - `revisar_*.sh`: `grep -oE "wa\.me/[0-9]+" revisar_X.sh` → deve retornar o **número do prospect** (nunca `5547984952690`).
     - **Gerar e-mail de proposta com CTA correto:** prefira o helper da skill `email-html-patterns/scripts/send_meeting_email.py` (já tem `wa.me/5547984952690` **hardcoded** no botão "💬 Chamar no WhatsApp" + texto na voz do prospect) em vez de escrever HTML na mão. *Hand-roll* sem o padrão da skill é a causa-raiz dos CTAs invertidos (o Jean rejeitou 11 e-mails de proposta por isso).

**Lembretes para acessar a PÁGINA DA EMPRESA (regra Jean 07/08):** quando agendar um aviso/lembrete cujo objetivo é o Jean **acessar a página da empresa** (LinkedIn company page, site institucional, portal do cliente) e agir, o aviso **DEVE trazer**: (1) o **link direto da página** (URL completa) e (2) a **mensagem pronta seguindo o padrão da mensagem de página da empresa** (até 750 chars: prova de pesquisa + dor + solução + CTA). Não entregar só "revisar a empresa X" — entregar o link + o texto. **Conexões LinkedIn mantêm o padrão próprio** (convite ≤200 chars, sem nome/cargo, via `validate_connection.py`). WhatsApp de lembrete segue o item 1 acima (mensagem detalhada + link wa.me). Ver exemplo em `references/regra-multicanal.md` (seção "Avisos ao Jean").

**Pitfall do envio por e-mail:** o token Google do Hermes envia **da conta do bot** (`hermestwogetherbot@gmail.com`), que é o login SMTP. Porém o e-mail chega ao destinatário com o **alias verificado** no "Send mail as" — ou seja, o remetente visual é `jean@twogetherapp.cloud` (propostas/comercial) ou `hermes@twogetherapp.cloud` (automação). Para enviar da conta do próprio usuário é preciso fazer OAuth na conta dele (google-workspace skill, que é bundled). **Sempre usar `--from jean` para propostas e `--from hermes` para automações.**

## Workflow de e-mail profissional (regra fixa)
- Todo e-mail enviado pelo Hermes mantém o **header** (gradient azul Twogether) e o **footer** (assinatura do remetente) fixos. Só o **corpo** muda conforme o contexto.
- O footer do e-mail usa os dados do remetente que está enviando (não hardcoded como "Jean Gomes" — usar `--from-name`, `--from-email`, `--from-title`).
- Identidades de envio:
  - `jean@twogetherapp.cloud` → propostas comerciais, respostas de proposta (regra: proposta/responder proposta → jean@)
  - `hermes@twogetherapp.cloud` → automações, agendamentos, e-mails de acompanhamento (regra: automação → hermes@)
- Sempre mandar **preview** antes de enviar para um prospect real. No `send_email.py` NÃO existe a flag `--preview` — o envio-teste para o seu e-mail é feito só com `--preview-destino jeangames15@gmail.com` (isso faz o script enviar PARA ESTE E-MAIL em vez do `--para`, sem tocar no prospect). Ex.:
  `python3 ~/.hermes/scripts/send_email.py --from jean --para <prospect> --assunto "..." --html <arq>.html --preview-destino jeangames15@gmail.com`
  ⚠️ **GOTCHA (case 24/08):** passar `--preview` (sozinho ou junto de `--preview-destino`) dá `error: argument --preview-destino: expected one argument`, porque o argparse não reconhece `--preview`. Nunca use `--preview`; use apenas `--preview-destino`. O preview vai para `jeangames15@gmail.com`, nunca para o prospect.

**Pitfall — identidade de envio:** o token Google envia do login SMTP (`hermestwogetherbot@gmail.com`), mas o destinatário vê o alias verificado no "Send mail as". O remetente visual é `jean@` ou `hermes@`, nunca o bot.

## Comunicação com Jean
- **Sempre se referir a Jean como "Jean"** ao marcar reuniões, enviar documentos de projeto/reunião ou pedir confirmação.
- **Nunca usar** "o usuário", "o cliente" ou "você" como substituto de "Jean" nesses contextos.
- **Tom:** amigável, persuasivo e confiável — menos formal, como um assistente técnico de confiança.
- **Mudanças em dossiês de produto / precificação / conteúdo da skill — REGRA DE REVISÃO (corrigido pelo Jean 24/08):** NUNCA edite `references/organizee-produto.md`, esta SKILL.md ou qualquer arquivo da skill de imediato quando o Jean pedir para *propor* ou *ajustar* algo (ex.: novo modelo de preços do Organizee, nova copy, reposicionamento). Primeiro monte o **relatório completo da proposta** e entregue para ele revisar; só aplique as edições após **aprovação explícita**. O Jean disse literalmente "não altere a skill/referências ainda, só me mande pra gente revisar" — respeitar isso evita rework. (Exceção: edições de correção factual solicitadas diretamente, ou quando ele disser "aplica já".) Para propsostas de preço/embalagem que ainda não foram aprovadas, registre o rascunho em `references/organizee-pricing-proposta.md` (NÃO altere a tabela de preços oficial do dossiê até o OK).

## Formato de entrega ao usuário
Tabela de contatos (Pessoa | Cargo | Onde achar) + canais oficiais (e-mail/tel/WhatsApp) + o **alerta do pitfall white-label** + sugestão de por onde começar. Ofereça os próximos passos (rascunho de mensagem, verificação técnica da integração) em vez de executar a venda. Quando o usuário pedir as mensagens, entregue os 3 formatos (WhatsApp / LinkedIn / E-mail) já com placeholders pra ele preencher.

## REGRA MULTICANAL (v1, Jean 05/08) — agendamentos que chamam atenção
Quando o Jean pedir "agendar contato / chamar atenção" para uma empresa engatilhada, montar o **combo completo** e agendar tudo (e-mail + WhatsApp + LinkedIn pessoal + LinkedIn/redes da empresa). Checklist e padrão de arquivos em `references/regra-multicanal.md`. Resumo:
- **E-mail**: 1+ confirmado + inferidos por padrão de domínio; assunto com ângulo; `--from jean`.
- **WhatsApp**: número comercial + mensagem curta (≤300 chars) citando site E sistema/portal; link `wa.me/55DDDnumero?text=urlencoded` direto.
- **LinkedIn pessoal**: perfis dos decisores + convite ≤200 chars (validar com `scripts/validate_connection.py`); link do perfil.
- **LinkedIn empresa/redes**: seguir página, comentar, DM — presença/legitimidade.
- **Avisos ao Jean** = crons one-shot `no_agent` com scripts `.sh` que imprimem mensagem + links; horários **variados** (intercalar WA e LI por empresa, ~1h+ entre canais); `deliver=origin`.
- ⚠️ **JANELA HORÁRIA (corrigido pelo Jean 13/08):** NUNCA agendar lembretes de revisão/contato após ~18h BRT — o Jean considera "sacanagem" (ex.: 21:30 da noite foi rejeitado). Padrão aprovado: **revisão geral de manhã (09:00 BRT)** + lembretes por empresa espalhados **entre 13:30 e 15:30 BRT** (a cada ~11 min, se forem muitos). Respeitar sempre: nada de contato após o horário comercial do Jean. Fuso cron = UTC (BRT = UTC−3): somar +3h no `schedule`.

### REVISÃO ANTES DO ENVIO (regra fixa, Jean 13/08)
**NUNCA enviar e-mail de prospecção/outreach automaticamente.** O fluxo é: (1) gerar os e-mails HTML e as mensagens, (2) agendar lembrete `no_agent` que só **mostra** o material para o Jean revisar, (3) o Jean aprova e só então o Hermes dispara — sob demanda, com `--from jean`. Lembrete que dispara e-mail direto sem revisão do Jean = violação desta regra. O e-mail de ENTREGA de enriquecimento (`enviar_enriquecimento_email.py`, identidade `hermes@`) é exceção pois é relatório interno, mas ainda roda em `--preview` por padrão.
- **Fuso do cron Hermes = UTC** (BRT = UTC−3): agendar `hora_brt + 3h` no schedule.

**Preferência do usuário (Jean): entrega de listas E de mensagens de abordagem em formato PRONTO PRA COPIAR no chat.** Aplica tanto a listas de leads quanto às mensagens de prospecção (WhatsApp/LinkedIn/Instagram) que o Jean vai mandar manualmente. Regras (corrigido 14/08 após várias iterações — o Jean usa o Telegram no CELULAR):

- **MENSAGENS DENTRO de blocos de código (```), METADADOS FORA.** Cada texto que o Jean precisa copiar/colar vai DENTRO de um bloco de código (que tem botão de "copiar" nativo no Telegram). Nome da empresa, cidade, e LINKS (wa.me, LinkedIn, Instagram, etc.) ficam FORA do bloco, como texto normal. NUNCA coloque prefixos tipo `💬 WhatsApp:` DENTRO do bloco — o bloco deve conter SÓ o texto limpo pra colar.
- **NUNCA entregue isso como arquivo HTML à parte pra baixar** — o Jean rejeitou categoricamente receber `.html` "só pra copiar texto". O próprio chat é o lugar de copiar.
- **Formato canônico (aprovado pelo Jean 14/08) — um por empresa:**
```
**① Nome da Empresa** 📍 Cidade/UF
🌐 wa.me: https://wa.me/55XXXXXXXXXXX · 🔗 LinkedIn: https://linkedin.com/company/...

<bloco de código com a mensagem WhatsApp — texto puro, sem prefixo>
<bloco de código com o convite LinkedIn — texto puro, sem prefixo>
```
  - Cada MENSAGEM em seu PRÓPRIO bloco de código separado (um pro WhatsApp, outro pro LinkedIn convite, etc.).
  - Linha de fora: nome + cidade + links clicáveis (wa.me do PROSPECT pra abrir a conversa com ele no zap do Jean, LinkedIn empresa, IG, FB).
- **Incluir sempre por empresa:** mensagem WhatsApp (copy-paste), convite LinkedIn validado (≤200 chars, sem nome/cargo, via `validate_connection.py`), link `wa.me` clicável (NÚMERO DO PROSPECT), e links de redes confirmados. Não misture empresas num só bloco gigante.
- ⚠️ **MENSAGEM IGUAL PRA VÁRIAS EMPRESAS = 1 BLOCO + LISTA (decisão Jean 26/08):** quando a mensagem de apresentação/abordagem é **idêntica** para um lote (ex.: as 4 advocacias recebem o mesmo pitch do Organizee), NÃO repetir o bloco de código por empresa. Entregar **UM ÚNICO bloco de código** com o texto + **uma lista de contatos** (nome + wa.me) abaixo, fora do bloco. Isso economiza tokens e evita repetição. Só fazer blocos separados por empresa se o texto MUDAR de fato entre elas (ex.: gancho por sub-nicho). Exemplo:
  ```text
  <texto único da mensagem>
  ```
  📍 BKS: https://wa.me/5547999433333 · SS&B: https://wa.me/5547991387939 · Becker: https://wa.me/5547996310700 · Auersvaldt: https://wa.me/5547997177644
  (Aplica a todos os formatos de mensagem da skill: 1º toque, apresentação de produto, combo, follow-up.)
- **Fácil de copiar** = sem tabelas, sem markdown pesado, sem formatação complexa, sem anexo HTML, mensagens em blocos de código isolados.
- Prefixos de ícone (usar SÓ FORA dos blocos, na linha de meta): 📍 cidade, 🌐 wa.me, 🔗 LinkedIn, 📷 Instagram, 📘 Facebook, 💼 LinkedIn empresa, ✉️ e-mail, 📞 telefone.
- Se o Jean pedir "só as que faltaram", **PERGUNTE quais ele JÁ abordou** antes de mandar todas — não assuma (contexto muda por sessão).
  - ⚠️ **PITFALL — over-delivery (case 14/08):** ao responder "manda as mensagens das que faltam", eu gerei/entreguei as **11 empresas** inteiras quando o Jean queria só as **2 pendentes** (Contjet/WebGroup). O Jean corrigiu: "manda só das duas que faltam". **Regra:** quando ele diz "só as que faltam", entregar APENAS o subconjunto não-abordado. Se não souber o estado, PERGUNTE (não entregue o lote todo). A mesma regra vale para envio de e-mails: "Enviar" de uma empresa isolada ≠ disparar o lote inteiro.
- **Atenção à direção do wa.me:** nos blocos de abordagem (o Jean inicia a conversa) o `wa.me` leva o NÚMERO DO PROSPECT; nos e-mails de proposta (o prospect te chama) o CTA leva o NÚMERO DO JEAN (ver matriz em `## Processo` item 3).
- **Template pronto de bloco de código:** `templates/bloco-contato-telegram.md` — copie o formato canônico de lá direto, não rederive do zero.
- **Follow-up de lead QUENTE que não confirmou call:** mensagem deve FECHAR dia/horário específico (nunca "durante a semana" em aberto — não marca). Padrão validado em 14/08 (Vancris): retomar + propor call HOJE + 1 horário fixo + link direto wa.me do prospect + condição de ignore. Ver `references/followup-lembrete.md` (canônico).

### PITFALL — bloco de código chega "achatado" vindo de CRON (caso 18/08, Jean no celular)
O formato canônico (meta fora, texto dentro de ```` ``` ````) renderiza perfeito quando o Hermes manda no CHAT. Mas o lembrete que vem de **cron `no_agent` (stdout do script .sh)** chegou para o Jean como **texto solto, sem o bloco copiável**. Causa: o Telegram nem sempre renderiza fences vindo de delivery de cron. **Regra:** quando o Jean reclamar que o lembrete veio sem bloco/copiar, **REENVIE manualmente no chat dele** no formato canônico (que renderiza). Não confie só no render do cron para a entrega final copiável.

### PITFALL — "Sulanis" vs "Solanis" (typo recorrente, 17/08)
O produto é **Solanis** (s-o-l-a-n-i-s). O typo "Sulanis" (s-u-l-a) apareceu DUAS vezes nesta sessão — uma na URL do WhatsApp da landing (`landing%20da%20Sulanis`) e outra numa explicação de patch. Validação obrigatória após editar qualquer texto/link da Solanis: `grep -ci "sulanis" <arquivo>` → deve ser **0**. O validador de keyword não pega isso; é revisão manual.

### REGRA — não cravar problema NÃO verificado do prospect (caso Scopel, 17/08)
Ao escrever mensagem de abordagem, **NÃO afirme que o prospect tem X problema específico se o dossiê não confirma** (ex.: "o portal não libera o boleto"). O Jean corrigiu: "nem tenho certeza se a plataforma realmente tem esse problema". Em vez disso, vire **OPORTUNIDADE**: "melhorar pré-venda e pós-venda usando os dados do sistema que vocês já têm — e ajudar a evitar inadimplência". Foca no benefício da Solanis, não acusa o sistema atual. Aplica em todos os textos (WhatsApp, LinkedIn, e-mail, lembrete).

## Automação — Pipeline de prospecção

Estrutura de trabalho em `~/prospeccao/`:

```
~/prospeccao/
├── pipeline.csv        # CRM simples: id,empresa,dominio,setor,cidade,contato_principal,cargo,canal,status,data_prospeccao,dossie_path,observacoes
├── dossies/            # 1 arquivo .md por empresa (template: dossies/TEMPLATE.md)
├── emails/             # HTML gerados (backup)
└── scripts/
    ├── prospectar.py           # bootstrap do dossiê
    └── send_proposal_email.py  # envio do e-mail de proposta
```

### Fluxo automatizado (por empresa-alvo)

**Comunicação com Jean:** nesta seção e em todo o pipeline, ao marcar reuniões ou enviar documentos, usar **sempre "Jean"** (nunca "o usuário" ou "você"). Tom amigável, persuasivo e confiável.

1. **Bootstrap**: `python3 ~/prospeccao/scripts/prospectar.py "Empresa" --cidade "Cidade/UF"` → web_search de site/contato/CNPJ + fingerprint do site institucional (WordPress? responsivo?) + cria linha no `pipeline.csv`.
   - ⚠️ `prospectar.py` roda **standalone** (terminal): `hermes_tools.web_search` só existe no ambiente `execute_code`, então o script tem **fallback via DuckDuckGo HTML** (`html.duckduckgo.com`) quando `import hermes_tools` falha. Com o fallback o domínio pode não ser detectado automaticamente — passar `--dominio site.com.br` explícito para o fingerprint funcionar. Mantenha esse fallback se editar o script.
   - O pipeline usa **upsert por empresa** (não duplica linhas ao rodar de novo).
2. **Completar o dossiê** (agente): decisores no LinkedIn (via web_search com aspas), fingerprint do **portal** via browser (`browser_console`), teste de endpoints de API (`curl`), verificação de white-label e app mobile do fornecedor. Preencher o `dossie.md`.
3. **Gerar 3 mensagens** (agente): WhatsApp curto + deep-link wa.me pro número do **vendedor**; LinkedIn em 2 partes (convite curto + follow-up); e-mail HTML com botão CTA.
   - **PITFALL de conteúdo (corrigido pelo Jean nesta sessão):** depois de descobrir que o SOAP é consumível e reescrever a proposta para oferecer a integração, **remover TODO detalhe técnico do e-mail** — NÃO citar nomes de operações do sistema (ex.: `InsereProspect`, `ListaUnidades`) nem jargão (`SOAP`, `web service`, `API`). Falar só em benefício ("o lead entra no sistema automaticamente", "resposta na hora com disponibilidade e valores"). A **exceção que o Jean MANTÉM**: citar a URL do portal deles (ex.: `vendasviiv.megaerp.online`) como prova de que pesquisamos — uma frase, sem detalhe técnico. Ver `references/multi-channel-launch.md` e `references/viiv-case.md`.
   - **Múltiplos alvos × múltiplos canais ("cobrir o máximo de terreno"):** quando o Jean manda uma mensagem por pessoa em cada canal, gerar uma **central de lançamento** (HTML) com um card por pessoa: botão que ABRE o canal já preenchido (WhatsApp verde `wa.me/<numero>?text=<urlencoded>`, E-mail azul `mailto:<email>?subject=&body=<urlencoded>`, LinkedIn azul-escuro = link do perfil) + textarea cinza com o texto copiável (clique seleciona). E-mails que são inferidos devem ser marcados "formato inferido" com aviso de testar antes do disparo em massa. **Personalizar o texto pelo cargo** (CEO → tom executivo; Finanças → eficiência/retrabalho; Novos Negócios → inovação; Marketing → leads do site sem digitação manual/ROI do tráfego). Gerar com script Python (`urllib.parse.quote` para os deep-links) e salvar em `~/prospeccao/emails/<empresa>-central-lancamento.html`. Ver `references/multi-channel-launch.md`.
4. **Enviar e-mail**:
   ```bash
   python3 ~/prospeccao/scripts/send_proposal_email.py \
     --para contato@empresa.com.br --empresa "Empresa" \
     --dominio empresa.com.br --dado "dado impressionante" \
     --preview   # primeiro: manda pro próprio e-mail pra conferir
   ```
   (sem `--preview`, manda direto pro prospect; remetente = **`jean@twogetherapp.cloud`** — regra do usuário: enviar proposta/responder proposta sempre sai como `jean@`, nunca como `hermes@`).
   - Rodapé do e-mail (contato do vendedor) = flag `--email`, default **`jean@twogetherapp.cloud`** (o tutanota pessoal NÃO vai mais no rodapé da proposta).
   - `--preview` entrega na caixa de conferência `--preview-destino` (default `jeangames15@gmail.com`) — separada do e-mail do rodapé. Sempre rodar `--preview` antes de enviar a um prospect real.
   - ⚠️ **PITFALL — template padrão tem claims HARDCODED** ("site não é totalmente responsivo", "carregamento lento"). Só use o template do `send_proposal_email.py` se o fingerprint da landing confirmar que ela é fraca/antiga. Se o site **já é moderno/responsivo** (ex.: WordPress feito por agência), essas frases são FALSAS e queimam a credibilidade → gere HTML próprio (`send_email.py --html`) com pitch de **conversão/CRO, SEO local e WhatsApp/funil**, e use o portal legado do cliente como gancho consultivo ("diagnóstico do portal"). Ver `references/viiv-case.md`.
   - ⚠️ **PITFALL — NÃO disparar e-mail pra endereço NÃO CONFIRMADO (case 13/08, Inovus):** ao receber "Enviar", CONFERIR no dossiê se o e-mail-alvo está marcado **CONFIRMADO (com fonte)**. Se for **INFERIDO** ou **NÃO LOCALIZADO** (ex.: Inovus só tinha formulário no site + Instagram), **NÃO enviar** — avisar o Jean e oferecer alternativas (DM Instagram / formulário do site / outro canal confirmado). Inventar `contato@empresa.com.br` pra satisfazer o parâmetro `--para` viola a regra "sempre confirmar dado com fonte". O `send_email.py` exige destinatário válido; sem e-mail confirmado, não force o envio — aborde pelo canal que existe. (Grupo Esteves→`contabil@estevesgrupo.com.br`, Carmelitas→`contato@carmelitas.com.br`, Contabilidade Olímpia→`contato@contabilidadeolimpia.com.br` foram enviados OK como `jean@`.)
   - **FLUXO DO COMANDO "Enviar" (padrão 13–14/08, 10/11 enviados assim):** quando o Jean responde **"Enviar"** a um lembrete `revisar_*.sh` ou pede "manda o e-mail da X", o passo-a-passo é: (1) abrir o dossiê da empresa e pegar o **e-mail CONFIRMADO**; (2) se não houver no dossiê, **NÃO invente** — pergunte ou espere o Jean informar (ele costuma dar o e-mail no chat, ex.: Inovus=`contato@inovuscontabilidade.com`, ANEXO=`proposta@anexoconsultoria.com.br`, RN=`contato@contabilidadern.com.br`); (3) **validar antes de disparar**: checar formato `^[^@]+@[^@]+\.[^@]+$` E `dig +short <dominio> MX` (registros MX = domínio real, ex.: Inovus/ANEXO/RN tinham MX no Google/Locaweb → ok); (4) enviar `python3 ~/.hermes/scripts/send_email.py --from jean --para <email> --assunto "..." --html email-<slug>.html`. **Nunca** envie o e-mail de proposta pro próprio e-mail do Jean (preview é só `--preview-destino`). O e-mail de **enriquecimento** (`enviar_enriquecimento_email.py`) é interno — não vai pro prospect.
   - **Rastrear o que já foi enviado:** num lote de N empresas, manter tabela de status (✅ enviado / ⏳ pendente / ⏸️ sem e-mail) e NÃO disparar em lote cego — o Jean manda "Enviar" empresa por empresa (ou "manda todos"). WebGroup ficou pendente nesta sessão por não ter e-mail no dossiê (abordar via LinkedIn).
   - 📭 **Sem e-mail comercial público?** Se a página /contato/ 404 ou não lista e-mail: extrair rodapé da home (telefones, WhatsApp, CNPJ, redes) via curl+regex `<footer.*?</footer>`; checar página de Política de Privacidade/LGPD (costuma ter e-mail institucional, às vezes em domínio diferente); `robots.txt` + sitemap para inventário de páginas. Se mesmo assim não houver e-mail → abordar por WhatsApp/LinkedIn (não travar). Ver `references/viiv-case.md`.
5. **Atualizar pipeline**: mudar `status` (novo → mapeado → contato → proposta → respondido → fechado/perdido) e registrar `observacoes`.
   - ⚠️ **PITFALL — atualizar `pipeline.csv` pode CORROMPER o arquivo (visto 03/08/2026)**: ler com `csv.DictReader` e regravar abrindo o handle em modo `"w"` **trunca o arquivo imediatamente**; se `writerows` falhar no meio (ex.: `ValueError: dict contains fields not fieldnames: None` — costuma ser linha em branco no fim do CSV com campo `None`), o arquivo fica pela metade e linhas inteiras somem. **Sempre**: (a) filtrar linhas vazias antes de escrever (`[r for r in reader if r.get("id")]`); (b) escrever num arquivo temporário e `os.replace(tmp, path)`; ou (c) montar o conteúdo completo em memória ANTES de abrir o handle de escrita. Se corromper, os reads anteriores (`read_file`) permitem reconstruir — manter as versões de leitura na memória da sessão.

### Triagem em lote (vários leads da fila de uma vez)
Quando a fila tem 3+ empresas `novo`/`mapeado` e uma campanha já está em voo, **NÃO parar
a prospecção esperando resposta** (preferência do Jean: pipeline nunca fica parado por um
único lead). Disparar **triagem paralela com subagentes** — 3 subagentes `leaf`, 2–3
empresas cada, cada um com checklist padronizado por empresa (portal/fornecedor → API
exposta → decisores → canais → fatos) e saída no formato fixo com classificação
**QUENTE/MÉDIO/FRIO**. Depois consolidar num ranqueamento e atualizar o pipeline.
Ver `references/batch-triage.md` (brief completo para delegar e formato de saída).

### Estágios do pipeline
`novo` → `mapeado` → `contato` → `proposta` → `respondido` → `fechado` | `perdido`

### Status de triagem em lote (classificação após ranquear a fila)
Depois de uma triagem em lote (ver `references/batch-triage.md`), o Jean decide o destino de cada categoria e o pipeline usa **status de classificação** distintos do funil de venda — documentados pela triagem 03/08/2026:
- `quente` — portal legado/API exposta = atacar. Manter ativo até abordagem.
- `aguardando` — médio: **não gastar esforço agora, deixar descansando** até o Jean voltar a mencionar (não remover, não dar follow-up). Ex.: San Marino, Construir, Deltaville, FA Urbanizadora, Yuny.
- `descartado` — frio: portal moderno/responsivo ou sem ângulo (ex.: Domma, Financial). Removido da fila de trabalho, mantido no CSV como histórico.
Regra do Jean: **não seguir prospecção esperando resposta de uma campanha em voo** (pipeline nunca para por um único lead); **verificar dados dos quentes antes de abordar** (re-confirmar API/portal/decisor com curl + web_search — não confiar só no resumo do subagente).

### Pós-enriquecimento: enviar e-mail de entrega ao Jean (PADRÃO)

**Sempre que terminar de enriquecer leads (dossiês + pipeline atualizados), enviar o e-mail de entrega ao Jean:**

```bash
python3 ~/.hermes/skills/business/b2b-prospecting/scripts/enviar_enriquecimento_email.py --auto-hoje
```

- Por padrão roda em **preview** (vai pra `jeangames15@gmail.com`, não dispara pra cliente).
- Pega automaticamente todas as linhas do pipeline com `status=mapeado` e `data_prospeccao=HOJE`.
- Gera HTML no padrão `email-html-patterns` (claro, B2B, gradiente Twogether, footer com dados do Jean) com 1 card por empresa.
- Identidade `hermes@` + intro "Aqui é o Hermes, assistente do Jean" (regra de automação).
- Para enviar de verdade (sem preview): adicionar `--enviar`.
- Para empresas específicas: `--ids CONTJET WEBGROUP-CONT ...`
- **Regra:** nunca pular esse passo após enriquecer — o Jean quer receber o resumo por e-mail sempre.
- ⚠️ **PITFALL — `--auto-hoje` só pega leads com `data_prospeccao=HOJE`** (visto 14/08): se rodar o script num dia **depois** do enriquecimento, ele diz "Nenhum lead para enviar" (os leads ficaram datados no dia anterior). Nesse caso use `--ids <ID1> <ID2> ...` explícitos, ou re-datados no pipeline. Não confunda com falha de geração.
- ⚠️ **PITFALL — dossiê fora do formato do parser = e-mail de enriquecimento VAZIO (pego 26/08/2026, parser CORRIGIDO no mesmo dia):** o `enviar_enriquecimento_email.py` lê os dossiês via `ler_dossie()`. Originalmente ele fazia regex por um formato EXATO (emoji nos cabeçalhos + campos bold standalone) e dossiês no formato do template oficial (seção `## 2.` em tabela) geravam e-mail com cards mas CAMPOS EM BRANCO. **Corrigido em 26/08:** `ler_dossie()` agora é TOLERANTE (aceita `## 2️⃣` e `## 2.`, e cai no `pipeline.csv` como fallback de empresa/domínio/cidade). **Regra de ouro mesmo assim:** todo dossiê repete no topo da seção 1 os 4 campos bold `**Razão social:**` / `**CNPJ:**` / `**Site:**` / `**Cidade:**` (ver `templates/dossie-template.md`, já alinhado). O contrato obrigatório do `ler_dossie()` é:
  - Campos na identificação como linhas bold **standalone** (NÃO dentro de tabela): `**Razão social:** <texto>`, `**CNPJ:** <texto>`, `**Site:** https://<url>`, `**Cidade:** <texto> · <resto>` — o `·` depois da cidade é OBRIGATÓRIO pro regex da cidade casar.
  - Cabeçalhos de seção **COM EMOJI**: `## 2️⃣ Decisores (quem contatar)`, `## 3️⃣ Canais oficiais`, `## 8️⃣ Observações`. O parser NÃO reconhece `## 2. Decisores` (sem emoji) nem `## 7. Próximos passos`; e exige a seção `## 8️⃣ Observações` (ausente no template antigo).
  - O `templates/dossie-template.md` estava DESATUALIZADO em relação a esse contrato (usava `## 2. Decisores`, tabela na identificação, e não tinha `## 8️⃣ Observações`) — por isso dossiês escritos a partir dele geravam e-mail vazio. O template foi corrigido em 26/08 para o formato do contrato; use-o como base.
  - **Validação obrigatória antes de enviar:** `python3 -c "import enviar_enriquecimento_email as e; print(e.ler_dossie('caminho/do/dossie.md'))"` e confira se `razao`/`cnpj`/`site`/`cidade` vieram preenchidos (não vazios/"NÃO LOCALIZADO"). Só dispara o e-mail após essa checagem passar.
  - ⚠️ **PITFALL — re-envio cria e-mail NOVO, não sobrescreve (pego 26/08):** o script manda SEMPRE um e-mail novo (não atualiza o anterior). Se o Jean reclamar "veio sem dado nenhum", quase sempre ele está lendo o e-mail da PRIMEIRA tentativa (que falhou/vazio) e não o reenvio. **Ação:** mandar o Jean conferir o horário/assunto do e-mail mais recente, e nunca assumir que o reenvio falhou só porque um e-mail antigo na caixa está vazio. O HTML gerado em `~/prospeccao/emails/enriquecimento-<data>.html` é a fonte da verdade — abrir e conferir se os campos estão preenchidos lá.
- ⚠️ **PITFALL — PITCH DA SOLANIS EXIGE PROVA SOCIAL (decisão Jean 26/08):** toda mensagem da Solanis (isolada OU combo) DEVE citar clientes reais como prova social — copiar da seção POSICIONAMENTO Solanis: **Positivo, ExperienceAI, Pichau, RH Brasil, MultiPedidos, Leilões do Brasil, Prosperium, Keys Investimentos, Pingo**. Não enviar pitch da Solanis sem citar ao menos 2–3 desses nomes (ex.: "Empresas como Positivo, Pichau e ExperienceAI já usam"). Exigência do Jean — diferencia de GEDs/agências e dá credibilidade. O `references/mensagem-apresentacao-produto.md` já traz as variações por segmento com prova social embutida; use-o como fonte, não escreva pitch da Solanis na mão sem os nomes.
- ⚠️ **PITFALL — CTA do e-mail de enriquecimento (case 13/08, CORRIGIDO 2×):** o `md_para_html` deste script convertia `💬 WhatsApp: (DDD) num` e links `wa.me/<num>` do dossiê em deep-link. Primeiro apontava pro **prospect** (invertido), depois eu over-corrigi pra `5547984952690` (Jean) — e o Jean rejeitou: "pra que eu vou querer um link pra abrir meu próprio WhatsApp?". **Estado final correto:** o script NÃO gera nenhum link — o número do prospect aparece como **texto puro** (ex.: `💬 WhatsApp: (11) 94445-6316`), pois o e-mail é entrega interna só pro Jean (sem CTA). Se reeditar o `md_para_html`, manter: remover/stripar qualquer `wa.me` (incl. o do Jean e o do prospect). Validar com `grep -c "wa.me" <html>` → **0**.

### Como puxar o pipeline
- Ver todas as linhas: `cat ~/prospeccao/pipeline.csv` (ou o agente resume em tabela)
- Ver pendências: linhas com status `novo`/`mapeado` = próximos a trabalhar.

### Descobrir se o prospect JÁ TEM automação de WhatsApp (antes de vender "conecto seu sistema")
- **Sempre investigar antes do pitch.** Se o prospect responde "já temos automação", o ângulo morre. Se ele tem automação na ponta **vendas** mas o **pós-venda** é manual (e-mail com SLA 24h, portal legado, Reclame Aqui ruim), o pitch REPOSICIONA para a lacuna de pós-venda data-driven.
- Sinais: página de contato com "CHAT/WHATSAPP", scripts do tema (`chat-popup-link.js`, `form-submit-redirect.js`), redirect pra `api.whatsapp.com`, subdomínio white-label de CRM (`<empresa>.hypnobox.com.br`), posts do fornecedor sobre o cliente ("<empresa> <fornecedor>"), infra chatbot no portal do fornecedor (`/wchat/`, `chatbots.js`), e canais reais revelados pelo Reclame Aqui.
- Receita completa + matriz Vendas×Pós-venda + exemplo Exto: `references/investigar-automacao-whatsapp.md`.

## Arquivos de referência
- `references/followup-lembrete.md` — **follow-up pós-janela inicial**: timing (manhã de 2ª feira / em torno do ponto de decisão) e **follow-up EXCLUSIVO de lead quente** com wa.me direto + mensagem em bloco de código + condição de ignore.
- `templates/outreach-messages.md` — modelos prontos das 3 mensagens de abordagem (WhatsApp, LinkedIn, E-mail) com placeholders. **Contém a regra de conteúdo do Jean: sem nomes de operações/jargão técnico nas mensagens ao prospect, mas SEMPRE citar a URL do portal deles como prova de credibilidade.**
- `templates/dossie-template.md` — template do dossiê de prospecção por empresa.
- `scripts/prospectar.py` — gera dossiê inicial de uma empresa (web_search + fingerprint do site + pipeline.csv).
- `scripts/adicionar_leads.py` — **insere novas linhas** no `pipeline.csv` (leads recém-descobertos) preservando CRLF/13 colunas/backup + deduplicação por `id`. Use quando `atualizar_pipeline.py` não serve (ele só faz upsert de existentes): `adicionar_leads.py --file leads.json`.
- `scripts/send_proposal_email.py` — envia o e-mail de proposta HTML via Gmail API (token OAuth do Hermes), com botão "Chamar no WhatsApp" já na direção correta (prospect → vendedor). **Remetente: `jean@twogetherapp.cloud`** (regra: proposta/responder proposta = `jean@`).
- `scripts/validate_connection.py` — **valida mensagens de convite LinkedIn** (regras Jean 03/08: máx. 200 chars, SEM nome/cargo do remetente) e **gera novas mensagens** a partir de templates. Uso: `python3 validate_connection.py "mensagem"` para validar; `--gerar "NomeProspect" "Empresa"` gera todas as opções; `--exemplos` mostra as válidas; `--multi "m1" "m2"` valida várias. Exit code 2 se alguma reprovar. **Sempre rodar ao gerar um convite LinkedIn.**
  - ⚠️ **PITFALL — BANNED word no nome da empresa (case ANEXO Consultoria, 14/08):** a lista BANNED do script inclui `"consultor"` — então um convite com "ANEXO **Consultoria**" é REJEITADO como "menciona cargo proibido" (o validador conta substring). **Workaround:** use só o nome-base no convite (`Olá! Acompanho a ANEXO e...`), sem o sufixo "Consultoria". NÃO remova "consultor" da BANNED list (ela pega cargo real do remetente, ex.: "sou consultor"); apenas ajuste o texto do convite. O mesmo vale para qualquer empresa cujo nome contenha palavra da BANNED list (ex.: "...Serviços", "...Tech" se houver overlap). Sempre rodar `--multi` com TODOS os convites do lote de uma vez para pegar esse tipo de erro de uma vez.
- `references/abecker-case.md` — caso white-label da Senior: como descobrir que o portal é do fornecedor, teste de REST público e o Homepay.
- `references/viiv-case.md` — caso de landing JÁ moderna (WordPress por agência): por que não usar o template padrão, como achar contatos quando não há e-mail comercial público, **mapear CEO/liderança via diretórios de CNPJ** e **inferir o formato de e-mail corporativo** (`nome.sobrenome@dominio.com.br`).
- `references/multi-channel-launch.md` — **central de lançamento multi-canal**: HTML com card por pessoa × canal (deep-link wa.me/mailto/LinkedIn + textarea copiável) para cobrir o máximo de terreno, matriz de personalização por cargo, a regra do Jean de **remover detalhe técnico do e-mail mas manter a citação da URL do portal**, e a **implementação do disparo agendado via `cronjob`** (jobs agente p/ e-mail automático vs `no_agent` p/ lembrete; sortear horários; ⚠️ caminho do script do cronjob é RELATIVO a `~/.hermes/scripts/` — só o nome do arquivo). `send_email.py` suporta anexo via `--anexo` (repetível).
- `references/email-verification.md` — **como validar e-mail inferido sem enviar** (SMTP `RCPT TO`) PITFALL: domínios **Microsoft 365** (Outlook) têm anti-enumeração bloqueio datacenter verificadores web dão falso negativo até para e-mail confirmado. Estratégia que funciona: **enviar monitorarbounce (NDR é silencioso para o prospect)**.
- `references/batch-triage.md` **triagem lote fila leads**: padrão análiseparalela (3 subagentes × 2–3 empresas)com checklist porempresa (portal/fornecedor → API → decisores → canais → fatos)formato saída fixo classificação QUENTE/MÉDIO/FRIO. Regra Jean: não parar prospecção esperando resposta uma campanha voo.
- `references/portal-providers-br.md` **catálogo fornecedores portal/ERP white-label BR** (Senior/megaerp.online, Universal, Anapro, Multidados VMulti, Sienge, Quéops, CAPYS, S2, Firebase/GestãoTop, TOTVS, **UAÚ, Sistema Delta, CvCRM, ExpertSystem**) assinaturas stack p/ leitura rápidapitfalls (site fora do ar → Wayback CDX, form-action/bundle revela provedor, portais duplos, **1 provedor legado = N leads: JVF+Le Mans no UAÚ, Constroi+Scopel no Quéops**).
- `references/engatilhado-hunting.md` — **expansão proativa de prospecção por setor ("engatilhado")**: quando o Jean pede para buscar mais empresas do ramo (menores, menos tempo de mercado, landing ruim ou sistema legado sem WhatsApp). Critérios, rodada única de curl por candidato (WP/WhatsApp/portal), leitura (tamanho da landing, WhatsApp no PORTAL ≠ no site), registro no `pipeline.csv` com status **`engatilhado`** e relatório HTML ao Jean. **Inclui o Scoring de quentura (OBRIGATÓRIO)**: matriz de pesos (portal/automação 35 · landing 20 · novidade 20 · porte 15 · canais 10), faixas (80+ MUITO QUENTE / 65+ QUENTE / 50+ MORNO), script `~/prospeccao/scripts/score_leads.py`, coluna `score_quente` no pipeline.
- `references/social-media-enrichment.md` — **enriquecimento por redes sociais**: perfis oficiais da EMPRESA (Instagram/Facebook/LinkedIn company/X/YouTube/TikTok) + perfis pessoais dos DECISORES (LinkedIn/IG/FB). Extrair do IG da empresa (funcionários em reels, agência parceira, hashtags), do LinkedIn (porte real, vagas = dores), e SEMPRE checar o decisor como sócio de outras empresas (`advdinamico` → holding/grupo — caso Q3: "empresa nova" que na verdade é braço imobiliário do Grupo Cerradão/Queiroz de Queiroz). **Inclui verificação de Google Meu Negócio (GMB)**: status SIM/NÃO confirmado por empresa; se NÃO tem → **oportunidade de serviço** (oferecer criação/otimização de GMB junto do produto). Registrar tudo no pipeline com fonte e reavaliar score quando achar grupo. **Decisão de TOM no pitch a partir da reputação no Reclame Aqui** (regra validada 05/08: JVF vs Le Mans): RA **ruim** (reclamações sem resposta, 0% respondidas, reputação Ruim/Regular) → **âncora de ataque** no pitch ("0% de resposta não combina com 45 anos de grupo"); RA **bom** (selo RA Verificada, reclamações todas respondidas) → **NÃO atacar** — virar **elogio + escala** ("vocês já cuidam do RA como poucos; automatizando o WhatsApp, o cliente nem precisa reclamar — mantém o padrão na escala do grupo"). A mesma métrica (RA) vira dor num prospect e fortalece noutro: checar a reputação ANTES de escrever o e-mail e escolher o ângulo.
- `references/cnpj-enriquecimento-fontes.md` — **fontes de CNPJ/decisores validadas (05/08)**: ReceitaWS (1ª chamada — QSA completo incl. holdings PJ + e-mail fiscal que revela o domínio do grupo), cnpja (QSA com faixa etária/holdings), cnpjcheck (S.A. com linha do tempo de entrada de sócios = janela de abordagem), cnpj.biz bloqueado por datacenter; lições: validar a cidade/matriz pela Receita antes de confiar no pipeline (Cemara/AVT eram Americana/SP) e QSA de família = abordagem familiar.
- `references/investigar-automacao-whatsapp.md` — **descobrir se o prospect JÁ TEM automação de WhatsApp** (checklist de sinais: scripts de chat do tema, subdomínio `<empresa>.hypnobox.com.br`, posts do fornecedor, `/wchat/`+`chatbots.js` no portal, canais no Reclame Aqui), matriz Vendas×Pós-venda para reposicionar o pitch, pitfall do grep bloqueado no terminal (→ `curl -o` + `search_files`) e o caso Exto (Hypnobox+Senior ativo → lacuna no pós-venda).
- `references/email-harvesting.md` — **captura exaustiva de e-mails de contato**: checklist de fontes (subpáginas de contato por assunto, política de privacidade/LGPD → e-mail do DPO, FAQ do Reclame Aqui, aba "Contact info" do Facebook, posts de vagas no LinkedIn/IG), decode da ofuscação Cloudflare `data-cfemail`, enumeração de subdomínios via CertSpotter (`webmail.`/`r.` revelam infra e trackers de e-mail), e a regra de higiene **CONFIRMADO (com fonte) vs INFERIDO (não usar em campanha)** + pitfall do padrão de e-mail inferido a partir de corretor.
- `scripts/cfemail_decode.py` — **decodifica e-mails ofuscados por Cloudflare** (`data-cfemail` XOR) em HTMLs baixados; varre pasta/arquivo e imprime o endereço + contexto. Usar quando a página renderiza `[email protected]`.
- `scripts/agendar_revisao_contato.py` — **gera os lembretes de revisão/abordagem por empresa** (padrão 13/08): cria `revisar_emails_contabilidade.sh` (geral, manhã) + `revisar_<slug>.sh` (1 por lead, tarde) e imprime o plano de `cronjob` para o agente executar. **Regra interna:** o `wa.me` nesses scripts aponta para o **número do PROSPECT** (Jean clica e abre a conversa com ele), NUNCA para `5547984952690`. Uso: `python3 agendar_revisao_contato.py --auto-hoje` (pega `mapeado`+data de hoje) ou `--ids ID1 ID2`. O cronjob é `no_agent` + `deliver=origin`; horários: geral 09:00 BRT, empresas 13:30–15:30 BRT (a cada ~11 min). Ver `references/lembrete-revisao-contato.md`.
- `references/landing-proposta-generica.md` — **landing page estática de proposta (Solanis⇄WhatsApp)**: estrutura em estilo Solanis (tema escuro, 6 blocos, seção Clientes — SEM mockup de celular nem seção "Para quem" do template verde antigo), regras de copy (sem jargão, CTA WhatsApp na voz prospect→Jean), preview/verificação. Arquivo canônico `~/prospeccao/landing/crm.html`, **publicado em `https://twogetherapp.cloud/crm/` (link curto)**. Deploy/rename no servidor: ver skill `vps-static-site`. Paleta/fontes/assets da Solanis: `references/solanis-assets-2026-08.md`.
- `references/solanis-assets-2026-08.md` — **Solanis.ai: paleta/tipografia exatas (#05080F/#0D1524/#E9F1FB/#5DB9F3, Instrument Serif/Sans + JetBrains Mono), como baixar os logos de cliente (curl UA+`-L`; experienceai é PNG não SVG; filtro monocromático em fundo escuro) e os argumentos/textos da Solanis para usar nos pitches.**
- `references/pipeline-csv-edicao.md` — **edição segura do `pipeline.csv` (CRLF + células com vírgula)**: pitfall real de 05/08 (reescrever com `','.join` manual corrompeu a linha Q3 de 13 para 25 colunas), padrão seguro com `csv.reader`/`csv.writer` (`QUOTE_MINIMAL` + `lineterminator='\r\n'`), receita de CORREÇÃO de arquivo já corrompido (rejuntar colunas 11..len-2 na observação) e validação pós-escrita (todas as linhas com 13 colunas). Sempre `cp pipeline.csv pipeline.csv.bak` antes de editar. **Script pronto:** `scripts/atualizar_pipeline.py` (uma chamada por ID, backup + validação automáticos).
- `references/prospeccao-lista-rasa.md` — **prospecção em duas fases (lista-rasa → escolha → enriquecer depois)**: cadência que o Jean prefere para retomar prospecção a frio — trazer lista rasa de candidatos por nicho SEM abrir dossiê, deixar o Jean escolher, e só depois enriquecer os escolhidos (registrar no pipeline + agendar lembrete). Inclui o filtro de prioridade (focar quem já usa WhatsApp na mão) e a ressalva de que `atualizar_pipeline.py` só faz upsert (não cria linhas novas).
- `references/email-prospeccao-padrao.md` — **estrutura padrão validada dos e-mails de prospecção HTML** (8+ empresas em 05/08): 3 blocos de cor do corpo, CTA WhatsApp na voz do prospect, assinatura Jean, **PROIBIDO rodapé "Enviado por Hermes · skill b2b-prospecting" + data** (correção do Jean 05/08), ângulos de copy por perfil de empresa, checklist pré-disparo (grep). Modelos canônicos: `~/prospeccao/emails/email_*.html`.
- `references/contato-dono-empresas.md` — **técnicas de contato direto do DONO** (validado 05/08): e-mail do dono é **INFERIDO pelo padrão de domínio** (`marcos@cemara.com.br`) e nunca destinatário único; **WhatsApp pessoal do dono não está em base pública** (via LinkedIn/corretor); matriz melhor-canal + e-mails/telefones/LinkedIn CONFIRMADOS das 6 empresas; banco em `~/prospeccao/contatos/contatos_6_empresas.md`.
- `references/estrategia-canais-e-campanha-paga.md` — **decisão de canais e quando pagar** (validado 05/08): taxas reais de resposta por canal (e-mail institucional 1–3% vs LinkedIn do dono 5–15% vs indicação 30–50%), o que cada canal atinge (institucional = secretária, LinkedIn = o dono), técnicas para ACHAR o dono (holding, eventos GRI/SECOVI, ponte de corretor ABecker, WhatsApp via redes), regras de copy pro dono (dinheiro > tecnologia, risco zero, gatilho de timing) e a **matemática honesta de campanha paga** no nicho (R$500/mês = ~10–15% de chance de 1 fechamento em 90 dias; Google Ads long-tail sim, LinkedIn Ads/Meta não; sequência grátis primeiro, pago só depois de medir). Quando o Jean perguntar "qual a melhor forma de contato?" ou "campanha paga funciona?", responder com esta matriz.
- `references/organizee-produto.md` — **dossiê do produto próprio do Jean (Organizee, SaaS de gestão de documentos)** com modelagem de preços fechada em 24/08 (3 planos fixos por GB/usuários/workflows: Básico R$99, Profissional R$299, Empresarial R$699/mês + **implantação fixa R$2.000** para todos os planos, sem fidelidade), stack técnica mapeada ao vivo (React Flow + OpenAI/RAG + OCR + S3 + multi-tenant), endpoints da API, clientes/prova social, ICP e posicionamento vs concorrentes. Use ao prospectar/vender o Organizee ou atualizar materiais dele.
- `references/email-organizee-apresentacao-template.html` — **template HTML do e-mail de apresentação do Organizee** (placeholders `[EMPRESA]` / `[NOME_DESTINATARIO]`). Copy: dor dos altos custos de GED tradicional (propostas opacas, implantação cara) → nosso valor inicial transparente (mensalidade a partir de R$ 99/mês, sem fidelidade) → como funciona (OCR/busca/aprovações/auditoria) → CTA WhatsApp (número do Jean, voz do prospect). **REGRA DE CONTEÚDO (24/08): NÃO cita a taxa de implantação (R$ 2.000) no e-mail de apresentação** — ela é tratada num follow-up. Exemplo real: `~/prospeccao/emails/email_robertorestcontadores.html` (FS Contadores).
- Landing do **Organizee** publicada em `https://twogetherapp.cloud/organizee/` (pasta `/var/www/html/organizee/index.html`, mesmo padrão visual da Solanis `/crm/`: tema escuro `#05080F`/`#5DB9F3`, fontes Instrument, standalone). Estrutura: Hero → Problema → Como funciona → Benefícios → **Planos** (Básico R$99 / Profissional R$299 / Empresarial R$699) → CTA → footer. **Mesma regra de conteúdo: cita SÓ a mensalidade (a partir de R$ 99/mês) — NÃO cita a implantação de R$ 2.000.** CTAs apontam pro número do Jean. Ajustes de layout pedidos (24/08): cards de Benefícios com emoji+título na mesma linha e descrição abaixo; padding-x no header no mobile (≤860px). Deploy/verificação: skill `vps-static-site`.
- `references/organizee-pricing-proposta.md` — **RASCUNHO HISTÓRICO** das propostas de preço de 23–24/08. O preço JÁ FOI APROVADO e aplicado em `organizee-produto.md` — este arquivo é só registro de deliberação, não usar como fonte.
- `references/organizee-advocacia-outreach.md` — **Organizee → Advocacia (validado 26/08):** ângulos de 1º toque consultivo por sub-nicho (banca com IA, multi-filiais, holding/sucessório, individual), ranqueamento informal por `score_quente` quando o Jean escolhe o nicho (vs. caça engatilhada), e canal preferido (WA confirmado no site / LinkedIn do sócio; e-mail de advocacia raramente listado). Copie as mensagens de consulta de lá.
- `references/spa-bundle-api-extraction.md` — **extrair a API real de um SPA (React/Vite) pelo bundle JS** sem auth: mapeia endpoints, stack e features (ex.: triggers de workflow, roles, OCR/LLM) + healthcheck + decodar JWT. PITFALL: token colado da URL expira em ~2min; refresh exige cookie httpOnly. Validado em 24/08/2026 no Organizee.
- `references/mensagem-apresentacao-produto.md` — **MENSAGEM DE APRESENTAÇÃO DO PRODUTO (pós-quebra-gelo)**: templates prontos de pitch direto do Organizee E da Solanis, variados por segmento (advocacia/contabilidade/clínica/imobiliária/varejo), seguindo as regras do Jean (não se apresentar, citar produto direto, diferencial de preço, link da landing, NUNCA citar R$ 2.000 de implantação). Usar QUANDO o Jean pedir "mensagem de apresentação do produto" após o retorno do 1º toque canônico.
- `references/organizee-advocacia-outreach.md` — **Organizee → Advocacia (validado 26/08):** ranqueamento das 4 advocacias de Joinville (BKS 92 / SS&B 78 / Becker 74 / Auersvaldt 60), ângulos por sub-nicho (banca com IA, multi-filiais, holding/sucessório, individual) e canal preferido (WA confirmado no site / LinkedIn do sócio; e-mail de advocacia raramente listado público). Complementa o `mensagem-apresentacao-produto.md` na hora do pitch.

## Como escolher o produto (matriz de decisão, decisão Jean 26/08) — ver references/mensagem-apresentacao-produto.md

O Jean decide produto por **dor do prospect**, não por produto. O agente só copia o template certo da matriz (`references/mensagem-apresentacao-produto.md`). PITFALL — NÃO adivinhar produto: perguntar ao Jean "Organizee (interno) ou Solanis (atendimento)?" quando a dor for ambígua.

| Dor do prospect | Produto | Template em `references/mensagem-apresentacao-produto.md` |
|---|---|---|
| Documento / processo interno / aprovação / versão perdida / AUDITAR | Organizee | Organizee → ADVOCACIA / CONTABILIDADE / CLÍNICA / IMOBILIÁRIA |
| Atendimento / lead / SAC / WhatsApp / pós-venda / QUALIFICAR | Solanis | Solanis → IMOBILIÁRIA / VAREJO / CONTABILIDADE / genérica |
| DOS DOIS (ex.: contabilidade com NF interna + dúvidas no WhatsApp) | ComBO | Combo → genérico / CONTABILIDADE / IMOBILIÁRIA |

- Na dúvida, perguntar ao Jean: "Organizee (interno) ou Solanis (atendimento)?" — não adivinhar.
- O combo só sai se o Jean confirmar "pode levar os dois". A pergunta no combo é ÚNICA ("Vocês já usam alguma solução dessas?"), NÃO repetida por produto.

## Enriquecimento em LOTE — padrão 13/08 (in-session para filas pequenas, delegação só para 20+)

**DEFAULT (fila ≤11 leads, ex.: as 11 contabilidades de 11/08): fazer DIRETO NA SESSÃO** — `web_search` em lotes de 3 queries/empresa + `write_file` por dossiê + `atualizar_pipeline.py` (1 chamada por ID) + disparar o e-mail de entrega (`enviar_enriquecimento_email.py --auto-hoje`). Sem rate limit, dados verificados na hora, controle total de sobrescrita. Ver seção "Pós-enriquecimento".

## Entrega de apresentação de produto — formato CANÔNICO (decisão Jean 26/08)

REGRA DE OURO: a apresentação de produto (Organizee/Solanis/combo) **nunca** se repete por empresa quando o texto é idêntico. Sempre entregar **UM ÚNICO bloco de código** + **uma lista de contatos** (nome + wa.me) abaixo, fora do bloco. Isso é o que o Jean copia/cola no Telegram do celular. Motivo: ele rejeitou categoricamente blocos gigantes e arquivos `.html` — o chat é o único lugar de cópia.

Exemplo de entrega combinada (texto único para N empresas):
```text
<texto único da apresentação>
```
📍 BKS: https://wa.me/5547999433333 · SS&B: https://wa.me/5547991387939 · Becker: https://wa.me/5547996310700 · Auersvaldt: https://wa.me/5547997177644

- Só fazer blocos separados POR EMPRESA se o texto MUDAR de fato (ex.: gancho por sub-nicho diferente). Mesmo assim, manter um bloco único por variante + lista de contatos daquela variante.
- NUNCA incluir `💬 WhatsApp:` ou prefixos DENTRO do bloco — o bloco é texto puro pra colar. Metadados (nome, cidade, links) ficam fora, na linha de contato.
- O `Saiba mais: <link>` e o fechamento ("Vocês já usam alguma solução dessas? / Se tiverem interesse, podemos marcar uma reunião") são **parte fixa do bloco** em todas as variantes (Organizee isolado, Solanis isolado, combo).
- Na combo, a pergunta é ÚNICA (não repetida por produto) + proposta de "apresentar as duas plataformas".
- Referência canônica de textos (NÃO rederivar): `references/mensagem-apresentacao-produto.md`.
- PITFALL — confundir o link do CTA (caso real, 24/08): no 1º toque, `wa.me` leva o PROSPECT (quem inicia a conversa é o Jean). Só em e-mail de PROPOSTA o CTA leva o número do JEAN. Nunca inverter.

## Debug de coleta de consumo (26/08)

PITFALL — JSONL de usage tá com token fields ZERADOS: o plugin `usage-metrics` registra eventos `llm_call` com `input_tokens: 0, cache_read_tokens: 0, ...`. O número REAL vem depois, populado pelo core, em `state.db` → `session_model_usage` (tabela `sessions` JOIN `session_model_usage` filtrada por `started_at`). Portanto:
- **NÃO somar tokens direto do JSONL** (`usage-*.jsonl`) — dá 0.
- O relatório do cron (`tokens_from_state_db` em `.hermes/plugins/usage-metrics/metrics.py`, ~L309) puxa de `state.db` e é o autoritativo.
- Diferença entre o total do dia (filtrando `session_id LIKE '20260826_*'`) e o relatório 21h = acúmulo pós-21h (noite/longa sessão). É normal.
- cache_read alto é REAL (modelos free + sessões longas reaproveitam contexto). Confirmar no `state.db`, não no JSONL.
- Troca de modelo hoje: `tencent/hy3:free → poolside/laguna-s-2.1:free` via Kilo Gateway (mid-day). Registra `gemini-3.6-flash` (1 chamada via api-key) como fallback L3.

Só use `delegate_task` para filas GRANDES (20+ leads) e, mesmo assim, **1 subagente por vez** ou com folga entre disparos — NUNCA 3 em paralelo no mesmo turno (vide pitfalls abaixo).

Quando o Jean pede "enriquecer N empresas", NÃO pesquisar
uma a uma no chat (inunda o contexto). Para fila grande, usar `delegate_task` em **rodadas**:
- **Até 1 subagente por rodada** (NUNCA 3 em paralelo — ver PITFALL 429 abaixo), cada um recebe **UM brief estruturado por empresa**:
- ⚠️ **PITFALL — rate limit na DELEGAÇÃO (observado 13/08/2026):** disparar 3 subagentes `leaf` em paralelo NO MESMO turno dispara **HTTP 429 "Rate limit reached for requests"** na API de delegação — 2 dos 3 lotes falharam e NÃO gravaram os dossiês (o 3º "rodou" mas também não entregou os arquivos de forma confiável). **Regra prática:** para filas pequenas (≤11 leads, ex.: as 11 contabilidades de 11/08), **NÃO delegue** — faça o enriquecimento **diretamente na sessão** com `web_search` (em lotes de 3 queries por empresa/rodada) + `write_file` por dossiê; é mais lento mas sem limite e com dados verificados na hora. Só use `delegate_task` para filas GRANDES (20+), e mesmo assim **1 subagente por vez** ou com folga entre disparos. **Sempre confira `~/prospeccao/dossies/` após qualquer delegação** — se os arquivos não existirem, o lote falhou silenciosamente e você retoma o trabalho na sessão (sem perder: o live transcript em `~/.hermes/cache/delegation/live/<deleg_id>/task-0.log` guarda as buscas feitas). dados JÁ conhecidos do pipeline (para não refazer e não contradizer), domínio/CNPJ, e a lista de seções OBRIGATÓRIAS do dossiê (Identificação, Decisores, Canais, Redes sociais, GMB, Stack/plataforma, Reclame Aqui, Observações/oportunidade). Exigir **CONFIRMADO (com URL da fonte) vs NÃO LOCALIZADO** e resposta em PT-BR.
- Cada subagente retorna o **dossiê em markdown pronto** (não dados soltos) → você valida os pontos críticos (decisores, GMB, RA) e consolida em `~/prospeccao/dossies/<id>.md`.
- Depois: atualizar o pipeline com `scripts/atualizar_pipeline.py` (1 chamada por ID) e gerar o relatório HTML único para o Jean.
- Passar SEMPRE no brief os dados já coletados (ex.: "portal UAÚ", "GMB não confirmado — revalidar", "decisor X já mapeado") — o subagente complementa em vez de refazer, e não contradiz o que já foi verificado.
- ⚠️ **PITFALL — subagente morre com HTTP 503 antes de escrever o dossiê final:** aconteceu 05/08 e 06/08 (3/3 subagentes com "Structurally heavy chat request capacity is busy"). O trabalho NÃO se perde: as buscas que ele fez ficam no **live transcript** em `~/.hermes/cache/delegation/live/<deleg_id>/task-N.log` (web_search/web_extract com os dados crus). Recuperação: extrair rapidamente as URLs coletadas com `search_files(pattern='https?://[^ )"\']+', path='~/.hermes/cache/delegation/live/<deleg_id>/', output_mode='content')`, abrir as fontes mais promissoras com `web_extract` e complementar com buscas diretas focadas para fechar as lacunas (QSA, e-mails, portais, RA). Não re-disparar o batch cego — a API está com capacidade saturada e vai falhar de novo.
- ⚠️ **PITFALL — subagente atrasado sobrescreve arquivos e injeta duplicatas/falsas no pipeline.csv (13/08):** num lote de 3, 2 morreram por 429, mas o 3º **terminou 7+ min DEPOIS** da sessão e (a) sobrescreveu `grupo-esteves.md` com versão concorrente, e (b) criou linhas **DUPLICADAS** no pipeline — `CONJET` como dup de `CONTJET`, e 2ª linha `GRUPO-ESTEVES` — com dados **FALSOS** (ex.: "Reputação negativa no Reclame Aqui" para Contjet, que na verdade não tem nenhuma reclamação). **Pós-delegação OBRIGATÓRIO:** (1) `cut -d',' -f1 pipeline.csv | sort | uniq -d` para achar IDs duplicados; (2) ler os dossiês gravados e conferir overwrite concorrente; (3) remover duplicatas com script Python preservando CRLF — `csv.writer(..., lineterminator='\r\n')` + montar tudo na memória ANTES de abrir o handle. Ver `references/pipeline-csv-edicao.md`.
- ⚠️ **PITFALL — subagente lê boilerplate do Reclame Aqui como reputação real (13/08):** o texto **"X é confiável, segundo os consumidores"** é **boilerplate de TODA página de empresa** do RA, NÃO classificação. Subagente marcou como "reputação positiva/confiável" indevidamente. Só confiar se houver **selo de reputação real** ou ≥10 reclamações avaliadas. Ausência de selo = tratar como **"sem dados"**. Sempre revalidar o campo Reclame Aqui de dossiês gerados por subagente contra a busca crua.
- **Fonte de CNPJ com melhor rendimento nesta sessão (05/08):** `ReceitaWS` (`https://www.receitaws.com.br/v1/cnpj/<cnpj>`) retorna **QSA completo incl. holdings PJ** (ex.: Q3 com 7 sócios = 3 PF + 4 holdings), **e-mail fiscal** (ex.: `fiscal.gqq@queirozdequeiroz.com.br` — revela o domínio real do grupo), telefone e capital — em UMA chamada, sem bloqueio. Para **S.A. com linha do tempo** (quem entrou quando, ex.: presidente novo 2025) usar `cnpjcheck.com.br`. Ver `references/cnpj-enriquecimento-fontes.md`.

## Bounces de e-mail — registrar, não reenviar (validado 06/08, case AVT)

Quando um e-mail da campanha volta como **bounce** (`Delivery Status Notification (Failure)` de `mailer-daemon@googlemail.com`, ex.: **550 5.4.1 Access denied** em Outlook/Exchange), o endereço é **inválido/inativo** → registrar como bounce nos 3 artefatos do pipeline e **não reenviar**:

1. **`~/prospeccao/pipeline.csv`** — no `observacoes` da linha do lead anotar `BOUNCE <data>: <email> INVALIDO - <código>. NAO reenviar. Canal valido: <confirmado>.`, e **remover o e-mail quebrado do campo `canal`** (deixar só canais confirmados válidos). Editar via script Python preservando **CRLF + BOM** (`encoding='utf-8-sig'`, `lineterminator='\r\n'`, `quoting=csv.QUOTE_MINIMAL`) e **backup antes** (padrão: `pipeline_backup_<data>.csv`).
2. **`~/prospeccao/contatos/contatos_6_empresas.md`** — trocar o status do e-mail (🔶/✅) para ❌ com a nota do bounce; atualizar a linha do resumo de canais e a legenda.
3. **Dossiê `~/prospeccao/dossies/<id>.md`** — nota de bounce na seção de decisores/canais + `[x]` na lista de próximos passos; indicar o **canal confirmado substituto** (ex.: `contato@`).

**Lição do case AVT (`thomas.fae@avt.com.br`):** e-mail **inferido** pelo padrão de domínio (`nome.sobrenome@dominio`) pode não existir como mailbox — o bounce **não invalida o padrão nem o lead**, só aquele endereço. Manter o lead no pipeline com o canal confirmado (`contato@`). Verificação de bounces na caixa: skill hermes-troubleshooting (`references/gmail-api-email-adapter.md`).