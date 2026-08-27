# Fornecedores de portal/ERP white-label no Brasil — knowledge bank

Catálogo de provedores de portal do cliente / ERP white-label encontrados na prospecção. Usado para: (a) reconhecer white-label rapidamente pelo domínio/assinatura, (b) caçar leads em escala (todos os clientes do fornecedor têm o mesmo problema), (c) montar pitch crível.

## Como usar

1. Ver o domínio do portal do prospect (ex.: `clientesabecker.megaerp.online`).
2. Procurar o fornecedor aqui → saber se é white-label e qual o padrão da stack.
3. Para caçar leads: `web_search "\"<dominio-fornecedor>\" loteadora OR incorporadora OR construtora"`.
4. Validar cada achado com fingerprint curl (ver SKILL.md passo 5).

## Tabela de fornecedores mapeados

| Fornecedor | Domínio do portal | Stack/assinatura | Situação do visual | Clientes encontrados |
|---|---|---|---|---|
| **Senior Sistemas — ERP MEGA** | `*.megaerp.online` | ASP.NET WebForms + DevExpress (`DXR.axd`), `WebResource.axd`, `__VIEWSTATE`, `LayoutTable`, URL `Login.aspx` | 🔴 **Windows XP** (tabelas, não responsivo — a própria Senior admite na doc) | ABecker (`clientesabecker.megaerp.online`), **Viiv** (`vendasviiv.megaerp.online`), Vimob |
| **Universal Software** | `cliente.portalunsoft.com.br/<empresa>` (ex.: `/donna`, `/pantera`) | Bootstrap 4.5 + jQuery + CSS custom + `meta viewport`, 0 `<table>` | 🟢 **Moderno** (login limpo, responsivo) | Domma, Pantera |
|Anapro (CRM imobiliário)|`<empresa>.anapro.com.br/anapro/p/pages/login/autenticar.aspx`|`.aspx` WebForms (`__VIEWSTATE`); login central novo em `login.anapro.com.br`; é o portal de **parcerias/corretor**, nem sempre o portal do cliente |Legado (aspx) | Exto (só parcerias — o portal CLIENTE é Multidados, ver abaixo) |
| **Multidados TI (VMulti WEB)** |`<empresa>.multidadosti.com.br/login.php` (ex.: `exto.multidadosti.com.br`) |PHP + Bootstrap/jQuery, 2FA e-mail, multilíngue, versão datada `VMulti WEB v.YYYY.MM.DD`; SOAP NuSOAP em `/webservices/` (WSDL `/_vmulti_c/webservices/index.php/?wsdl`) + REST Swagger em `/api/json/`; endpoints `*_Mega*`/`autentica_contato_mega.php` = integração ERP **Mega** |**Legado** (Bootstrap/jQuery clássico, desktop-first, LayoutTable) | Exto (portal cliente) |
| **Sienge (Softplan)** ERP construção civil |`<empresa>[-novo-portalcliente].sienge.com.br` (ex.: `deltaville-novo-portalcliente.sienge.com.br/authentication/signin`); ERP em `<empresa>.sienge.com.br/sienge/` |AngularJS 1.x + Angular Material (SPA, socket.io, cloud Oracle), login CPF/CNPJ+senha, módulos boleto/atualização cadastral/atendimento/FAQ; config do portal (`admData` no HTML) vaza emails setoriais + URLs internas |**Moderno** (produto comercial mantido, cloud, responsivo) mas AngularJS 1.x legado | Deltaville |
| **Quéops**`portaldocliente.<empresa>.com.br`|`© 2009-2026 - 4.7.1.0 \\\\| Quéops`bootstrap 🟡/🔴antigo (2009)Constroi Imobiliária |
| **Fidelity Software**`portal.fidelitysoftware.com.br/main/login?code=<N>`(código=empresa; ex.:`code=3`Construir)|página login única genérica (`Fidelity Login`), usp://senha simples, white-label SaaS multi-tenant; página de entrada pede "código empresa" |**Moderno/neutro** (SaaS atual, sem stack legada aparente)ConstruirLoteadora (portal cliente) |
| **S2 Holding** | `portalcliente.s2holding.com.br` | bootstrap | 🟡 | (S2 — grupo imobiliário) |
| **CAPYS CRM** | `portal.capys.com.br` | `.aspx` (`BoletoDiversos.aspx`) | 🔴 antigo | (CAPYS) |
| **Firebase/Google App** (portal próprio, grupo c/ braço de software)|`<marca>.web.app` (ex.: `financial-imobiliaria.web.app/autentica-codnome`) |Angular/Ionic **PWA** (manifest, mobile-first, cordova); backend REST própria tipo `app.<erp>.com.br/api/index.php` (401 `"A Token not found in TokenStorage"`); pode ser dev **in-house** (Financial Informática Ltda — termos de uso revelam) |**Moderno** (PWA) — frio p/ troca de portal | Financial Empreendimentos (Financial Negócios Imobiliários) |
| **TOTVS — Linha RM** | portal de cliente da incorporadora | doc TOTVS pública | 🟡 | (clientes TOTVS) |
| **UAÚ** | `uauweb.uau.com.br/PortalUAU_Site/UauWeb/Login/LoginUsuario.aspx` (a empresa linka o portal no próprio site, ex.: `central-do-cliente-2`) | **ASP.NET WebForms** clássico (`PortalUAU_Site/UauWeb/Login/LoginUsuario.aspx`, session/login de usuário+senha) | 🔴 legado | **JVF** (`jvf.com.br`, Goiânia), **Le Mans Urbanismo** (`lemansurbanismo.com.br`, Piracicaba) — 2 clientes no MESMO provedor |
| **Sistema Delta** | `<empresa>.sistemadelta.com.br/Ares/portalWeb/login/login.html?cid=<empresa>` | **ASP.NET** (`Ares/portalWeb`), login com `cid` (código cliente) | 🔴 legado | Cemara Loteamentos (`cemara.com.br`, Rio Preto/SP) |
| **CvCRM** | `<empresa>.cvcrm.com.br/cliente/` (ex.: `innovarincorporacoes.cvcrm.com.br`) | `painel-cliente` (Vue), Analytics UA antigo (`UA-35126492-2`), `<html lang="pt-pt">` | 🟡 terceirizado, portal separado do site | Innovar Urbanizadora (`innovarurbanizadora.com.br`, Marau/RS) |
| **ExpertSystem** | `portaldocliente.expertsystem.com.br/entrar/<empresa>` (ex.: `/avt`) | Portal third-party multi-tenant (20KB login) | 🟡 neutro | AVT Incorporadora (`avt.com.br`, GO) |

## Assinaturas de stack → leitura rápida

- `DXR.axd` + `__VIEWSTATE` + `.aspx` + `LayoutTable` → **ERP desktop-convertido, Windows XP** → lead quente.
- `bootstrap` / `react` / `vue` / `angular` + `meta viewport` + 0 `<table>` → **moderno/responsivo** → desqualifica o pitch de portal.
- `wp-content` / `wp-includes` → WordPress → 100% do cliente (landing própria = caminho livre, mas não é portal).
- Resposta vazia no curl → bot-detection/block → usar browser.

## Empresas do segmento loteadora/incorporadora já prospectadas (2026-07)

Filaquente (mesmo padrão ABecker)**Viiv Empreendimentos** (Catanduva/SP). Fila média San MarinoUrbanismo (Jaboticabal/SP)ConstruirLoteadora (Assis/SP)Deltaville (Brasília/DF)Financial (Campo Grande/MS)Exto (SP)FAUrbanizadora (RS)Constroi (Monte Carmelo/MG)Yuny (SP). DesqualificadoDomma (portal moderno).

Triagem 2026-08 (Deltaville/Financial/Exto) resolvida: **Deltaville→Sienge** (moderno, MÉDIO; site principal fora ar, 2016), **Financial→Firebase/GestãoTop in-house** (FRIO), **Exto→MultidadosVMulti (legado)Anaproparcerias (aspx)=QUENTE (2 portais fragmentados, nota RA 6,2, APIs SOAP+REST expostas). Detalhes por empresa`batch-triage.md`formato. Pitfall`*.megaerp.online`NÃO vale p/ Exto: "mega" ali integração ERP Mega Multidados, não portal Senior.

Triagem 2026-08 complemento (2º batch, Constroi/SanMarino/Construir + FA/Yuny — 2 subagentes falharam 503, dados recuperados dos live transcripts): **Constroi→Quéops** (ASP.NET MVC5.2/IIS10, login CPF/CNPJ) **QUENTE**; **SanMarino→portal próprio** (`portaldocliente.sanmarinourbanismo.com.br`, Cloudflare+AWS 18.228.78.185, login CPF/CNPJ) MÉDIO; **Construir→Fidelity Software** (`portal.fidelitysoftware.com.br/main/login?code=3`, sem API pública) MÉDIO; **FA Urbanizadora→portal PHP self-hosted custom** (POST `/area-cliente`, portal corretor próprio, tudo 404 = sem API) MÉDIO; **Yuny→portal próprio** (`clienteyuny.com.br:82`, porta 82 = IIS legado clássico) MÉDIO. Sem WSDL/REST exposto em nenhum dos 5; decisores mapeados por LinkedIn/diretórios CNPJ.

## Pitfalls

- **Nem todo white-label é datado**: Universal Software e Anapro entregam portais modernos. O fingerprint (não o fato de ser white-label) decide quente vs frio.
- **`*.megaerp.online` é o jackpot**: concentra vários clientes Senior com o mesmo portal antigo — vale varrer o Google inteiro por ele antes de qualquer outra fonte.
- **Gelot** (gelot.com.br, portal React) *fornecedora* software gestãoloteamentos (Softcon)não loteadora seria alvo B2B2B/parceria, não cliente redesign direto.
- **Site da empresa fora do ar / DNS quebrado** (SERVFAIL, ou erro "private/internal network address" no web_extract/browser) → NÃO desistir: usar Wayback. CDX `http://web.archive.org/cdx/search/cdx?url=<dominio>/*&fl=timestamp,original,statuscode` lista capturas; HTML **cru** (sem toolbar) = `https://web.archive.org/web/<ts>id_/<url>`; grep por links/iframes/form-actions do portal. (Deltaville 2026 tinha DNS dos nameservers caído — portal recuperado via capturas de 2017/2024/2026.)
- **A `action` do form de login revela o provedor**: ex. `autentica_contato_mega.php` → Multidados + integração ERP Mega; `autentica-codnome` → app Firebase. Nome de endpoint com `*_Mega*`/`*_MegaCRM*` no WSDL = integração com ERP Mega, **não** portal megaerp.online.
- **Em SPA (Angular/React), o bundle revela o backend**: baixar `main.<hash>.js` e `grep -oE 'https?://[^"]+'` → URL da API (ex.: `app.gestaotop.com.br/api/index.php`). Retorno `401 {"message":"A Token not found..."}` prova que a API existe e é autenticada.
- **Portais duplos são comuns**: uma empresa pode ter portalCLIENTE (boleto/contrato)fornecedor portal PARCERIAS/corretor deoutro (Exto: Multidados + Anapro)mapear dois, legado vira ângulo venda.
- **Operações de chatbot no WSDL do fornecedor = gancho de pitch**: ao listar operações do SOAP (ver`batch-triage.md`passo B), procurar nomes tipo`acordos_fechados_chatbot``confirmar_acordo``record_utterance``wchat_*`(achado na Exto/Multidados 03/08/2026). Prova que o **fornecedor já vende infra de chatbot** pro setor — pitch vira *"seu fornecedor já tem infra de chatbot no sistema; conecto isso ao seu WhatsApp com a qualidade da sua marca"*, sem trocar de plataforma.
