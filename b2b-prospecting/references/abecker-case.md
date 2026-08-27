# Caso ABecker — prospecção B2B (redesign de portal + landing)

Pesquisa feita em 31/07/2026: usuário queria oferecer serviço de melhorar a área de cliente ("parece Windows XP") e a landing page de uma empresa-alvo.

## Empresa
- **ABecker** — loteadora/incorporadora imobiliária, Joinville/SC. Uma das maiores do Brasil: +59 mil lotes, 19 mil entregues, 201–500 funcionários, ~R$ 5 bi em urbanismo projetado.
- Site: abecker.com.br (WordPress) · Portal cliente: `clientesabecker.megaerp.online`
- Grupo com vários CNPJs: ABecker Empreendimentos Imobiliários (05.220.639/0001-04), AB.Infraestrutura, ABecker & IJM, etc.

## Contatos mapeados
| Pessoa | Cargo | Onde achar |
|---|---|---|
| Anderson Becker | CEO/fundador (20+ anos, premiado — Prêmio Líderes do Brasil) | `br.linkedin.com/in/anderson-becker-376940258` |
| Mauricio Felipe | Executivo sênior (8k seguidores, 500+ conexões, Blumenau) — provável head comercial/mkt | `br.linkedin.com/in/mauriciosfelipe` |
| Jackson Farias Bento | Designer Gráfico | `br.linkedin.com/in/jackbento` |
| Isadora Ayame Sato | Engenheira Civil | `br.linkedin.com/in/isadorasato` |
| Aminadabe Miranda | Analista em Geociências (Chapecó) | `br.linkedin.com/in/aminadabe-miranda-541a3b65` |

Canais oficiais (página de contato): `contato@abecker.com.br`, (47) 3227-7103, WhatsApp Vendas (47) 9 9265-2775, Pós-vendas (47) 9 8846-7478, Rua Expedicionário Holz 550 – 11º Andar – Joinville/SC.

## 🔑 Descoberta crítica — portal é white-label da Senior Sistemas
O "portal estilo Windows XP" NÃO é da ABecker:
- Host: `clientesabecker.megaerp.online` → `megaerp.online` é operado pela **Senior Sistemas** (ImmuniWeb confirma "seems to be operated by Senior Sistemas").
- Stack detectada no browser (`browser_console`): ASP.NET WebForms (WebResource.axd, `__VIEWSTATE`) + DevExpress (DXR.axd) + `App_Themes/MegaLayout` (tema de produto de terceiro). 18 `<table>` + 2 frames = layout table-based, não-responsivo.
- **A própria Senior admite na documentação oficial (suporte.senior.com.br) que o Portal de Clientes do ERP MEGA "não possui design responsivo"** — citação útil para o pitch.

## 🔍 Verificação de APIs (31/07/2026) — resultado: SEM REST público
Usuário pediu "verifique as APIs". Teste prático no host do portal:
- Todos os endpoints REST comuns retornam **404**: `/api`, `/api/`, `/swagger`, `/swagger/index.html`, `/v1`, `/rest`, `/Service`, `/api/Login`, `/homepay`, `/Mobile`, `/api/mobile`, `/swagger/v1/swagger.json`.
- Login = WebForms puro (`__VIEWSTATE`, `__EVENTVALIDATION`, captcha `pnlLogin_captcha`, postback). Zero endpoints consumíveis por frontend externo.
- A Senior documenta **APIs internas do produto** (login `integra.mega`, senha via ticket): serviços `IntegraTitulosEntrada` / `IntegraTitulosPagamento` — usados na Integração ERP Banking (webhooks boleto/BTG). São integração back-end entre módulos, **não** expõem dados de clientes para terceiros.
- A Senior tem app mobile oficial **Homepay** para o Portal de Clientes MEGA — o problema "mobile" já tem resposta do fabricante.

**Conclusão corrigida:** a hipótese inicial "portal próprio white-label consumindo as APIs do MEGA" (primeira versão deste case) era **INVIÁVEL** — não há REST público de consumo. O pitch realista: landing primeiro + auditoria do portal + opções via Senior (customização) ou migração com integração pontual combinada (arquivo/SQL/API específica contratada).

> ⚠️ **Atualização 02/08/2026 (case Viiv, mesma stack):** esta conclusão testou **só REST** e é **incompleta**. O catálogo `dev.mega.com.br/apis/` lista SOAP para o Vimob (`WsPortalVendas`) e para o Portal de Clientes (`WsPortalClientesApi`), e no servidor da Viiv o `.asmx` respondeu HTTP 200 com consumo externo confirmado (fault de auth). **Antes de concluir "sem API", testar também SOAP/ASMX** (`.asmx`, `?WSDL`) — ver `references/viiv-case.md`.

## Consequência para o pitch
- **Landing (abecker.com.br):** WordPress, 100% deles → caminho livre para redesign mobile-friendly. 🟢
- **Área do cliente:** módulo do ERP Senior → ABecker não pode "mandar redesenhar". Opções: (a) customização junto à Senior (dona do código), ou (b) **migração** pra um portal próprio com integração pontual combinada com a Senior. NÃO prometer "me redesenho a tela" nem "consumo a API pública" (não existe). 🟡

## Estratégia de abordagem sugerida
1. **Mauricio Felipe** (executivo, rede grande) ou **CEO Anderson** — para o CEO chegar com valor estratégico: "seu portal parece de 2003, a Senior admite que não é responsivo, e o app deles (Homepay) é limitado; posso fazer a landing mobile-first e entregar um diagnóstico/roadmap do portal de clientes (UX, mobile, boleto/contrato)".
2. **Jackson Bento** (designer) — porta de entrada pelo redesign da landing WordPress.
3. Abordagem em 2 frentes: **landing = serviço fechável rápido** (prova de valor), **portal = auditoria + roadmap** (venda consultiva), nunca promessa de "mexer na tela da Senior".

## Lições reutilizáveis
- Verificar SEMPRE o domínio do produto vs domínio do cliente antes de prometer redesign.
- Snippets do `web_search` são fonte primária quando agregadores de CNPJ bloqueiam (Econodata = captcha).
- Perfil individual do LinkedIn bloqueia extract → buscar cargo via `web_search` com aspas.
- Para oferecer melhoria de "área de cliente": testar REST público na prática (curl nos paths comuns) e **não** confiar só na doc do fornecedor — "tem API documentada" (interna, ex.: `integra.mega` p/ banking) ≠ "API pública de consumo".
- Se o fornecedor do ERP tem app mobile próprio (ex.: Homepay), o pitch de "portal mobile" perde urgência — reorientar para auditoria/migração.
