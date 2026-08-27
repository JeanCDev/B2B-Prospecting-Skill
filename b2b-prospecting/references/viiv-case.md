# Caso Viiv — landing já é moderna → pitch de conversão/SEO (não redesign)

Pesquisa feita em 02/08/2026: preparar proposta para Viiv Empreendimentos (mesma stack de portal da ABecker).

## Empresa
- **Viiv Empreendimentos** — loteadora/incorporadora, Catanduva/SP, **coligada ao Grupo Cerradinho** (um dos maiores produtores de etanol do país). Presença em SP, GO, MG e MS.
- Site: viivempreendimentos.com.br (WordPress) · Portal cliente: `vendasviiv.megaerp.online`
- CNPJ 15.030.103/0001-71 · Central de vendas (17) 3311-2400 · WhatsApp (17) 3311-2409
- Portfólio: 8 loteamentos (Boulevard by Viiv, Viven Vista do Sol, Residencial Horizon, Ecoliiv, Liiv Reserva das Nações, Cidade Alta, Loteamento OT)

## 🔑 Lição principal — NÃO reusar o template padrão da proposta às cegas
O `send_proposal_email.py` tem frases HARDCODED de que o site "não é totalmente responsivo" e "tem carregamento lento".
Para a Viiv isso seria **falso**: a landing é WordPress moderno, responsivo, com .webp/Elementor/Yoast, feito pela agência Aventum.

**Regra:** antes de gerar a proposta, fazer o fingerprint da landing (passo 4 do processo). Se o site JÁ é moderno:
- ❌ NÃO usar o template padrão ("site feio/antigo/lento") — queima a credibilidade com a empresa.
- ✅ Mudar o pitch para **conversão (CRO)**, **SEO local** ("lote em Catanduva") e **integração WhatsApp/funil de captação**.
- ✅ Usar o **portal do cliente legado** (white-label, estilo 2003) como gancho consultivo/bônus — "diagnóstico do portal" em vez de "redesign".
- ✅ Para mensagem sob medida, gerar **HTML próprio** (via `send_email.py --html`) em vez do template fixo do `send_proposal_email.py`. Guardar em `~/prospeccao/emails/<empresa>-proposta.html`.

## Como achar contatos quando a página /contato/ dá 404 (ou não lista e-mail)
- `curl -s <site>/ | grep -oiE "[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}"` na home → muitas vezes retorna vazio.
- **Extrair o rodapé**: `curl -s <site>/ | python3` (regex `<footer.*?</footer>`, strip tags) → telefones, WhatsApp, endereço, CNPJ e redes sociais vivem lá.
- **Página de Política de Privacidade / LGPD** costuma ter e-mail institucional (a Viiv tinha `lgpd@viiv.com.br`, domínio diferente do site).
- `robots.txt` + `sitemap_index.xml` revelam o inventário de páginas (sobre, empreendimentos, canais de atendimento, portal do cliente).
- **E-mail comercial pode simplesmente não existir publicamente** → o canal de abordagem vira WhatsApp/LinkedIn (não travar esperando achar e-mail).

## 🏢 Liderança mapeada + inferência de e-mail corporativo (02/08/2026) 🔑
Como achamos o CEO e o formato de e-mail da Viiv (a Viiv não lista e-mail comercial, mas isso não travou a prospecção):
- **Diretórios de CNPJ via web_search** renderam o quadro societário completo no snippet (sem precisar pagar):
  - `cnpj.biz/15030103000171` → "**Tulio Soubhia Ribeiro - Presidente**; Caio Fernandes Dias - Conselheiro de Administração; Francisco Sciarotta Neto; Andrea Sanches Fernandes; Luciano Sanches Fernandes - Diretor; Silmara Sanches Fernandes".
  - `econodata.com.br/consulta-empresa/...` → mesma estrutura, mostra sócios/acionistas da holding (Cerradinho Participações).
- **CEOs de grupos grandes vêm da holding:** a Viiv é coligada ao **Grupo Cerradinho** (família Sanches Fernandes) — o Presidente da Viiv (Tulio) e os conselheiros (Luciano, Andréa, Silmara, Caio) são da família controladora. Buscar `"<empresa> Grupo"` revela essa cadeia.
- **Perfis LinkedIn achados por web_search** (buscar `"<nome> linkedin"` / `site:linkedin.com/in "<empresa>"`):
  - Tulio Soubhia Ribeiro: `br.linkedin.com/in/tulio-soubhia-ribeiro-27178396`
  - Andrea Sanches Fernandes: `br.linkedin.com/in/andrea-sanches-fernandes-95aa25281`
  - Funcionários: João Paulo Lauria (Finanças, Wharton) `br.linkedin.com/in/joão-paulo-lauria` · Marcelo Piola (Marketing) `br.linkedin.com/in/marcelopiola` · Bruno Bicho Salles (Novos Negócios) `br.linkedin.com/in/bruno-bicho-salles-170ba7197` · Mariley Tonarqui (Adm-Financeiro) `br.linkedin.com/in/mariley-tonarqui-22936aa7`.
  - ⚠️ LinkedIn bloqueia scrape/browser (authwall) → coletar os handles via search snippets; NÃO tentar abrir o perfil no browser sem login.
- **Formato de e-mail corporativo inferido de fonte pública:** `cnpja.com` / `mestregeo.com.br` expõem o e-mail de um sócio/diretor (ex.: `mariley.tonarqui@viivempreendimentos.com.br`). Com UM exemplo, o padrão `nome.sobrenome@viivempreendimentos.com.br` permite inferir e-mail de qualquer funcionário mapeado (ex.: `tulio.soubhia@...`). → mais um canal de abordagem além de WhatsApp/LinkedIn.
- **Ranking de alvos p/ conexão (padrão do Jean):** 1) CEO/dono (Tulio) — decisor final; 2) Finanças/Novos Negócios (João Paulo, Bruno) — abertos a tecnologia; 3) Marketing (Marcelo Piola) — melhor porta de entrada técnica (entende o valor da integração); 4) Central de Vendas — canal de resposta direto.

## Portal (mesmo da ABecker) — MAS com SOAP público consumível 🔑
- `vendasviiv.megaerp.online` = white-label **Senior Sistemas** (Vimob/MegaLayout, ASP.NET WebForms, DevExpress, table-based, login com captcha) — confirmado via curl.
- **Descoberta (02/08/2026):** o produto **Vimob expõe SOAP publicamente**:
  - `https://vendasviiv.megaerp.online/wsportalvendas/WsPortalVendas.asmx` → HTTP 200, WSDL público (120 KB, namespace `http://www.civilweb.com.br/`).
  - **33 operações**: `InsereProspect`, `InsereProposta`, `InsereFichaAtendimento`, `ListaEmpreendimentos`, `ListaUnidades`, `ListaGaragens`, `ListaValoresUnidade/Garagem`, `ListaEspelhoDeVendas`, `ObterPropostaFormaPagamento`, `AtualizarStatusAnaliseCredito`, `ReprovaProposta`, etc.
  - **Prova de consumo externo:** SOAP POST com login/senha inválidos → `soap:Fault` "Não foi possível dar continuidade a autenticação, favor verificar login/senha!" = serviço processa chamadas de fora, só exige credencial. SOAP 1.1 e 1.2 OK.
  - **Credencial:** a empresa cadastra no Vimob (admin) → `Cadastros / Usuários de Integração` → login/senha + marcar a API. **Sem ticket ao fornecedor** — bom argumento de venda.
  - **Doc oficial:** Postman `documenter.getpostman.com/view/9285023/SVzxafvX` · catálogo `dev.mega.com.br/apis/` (Vimob → `WsPortalVendas [SOAP]`).
- **Correção do roteiro ABecker:** landing 🟢 livre; portal **🟢 viável p/ integração externa via SOAP** (não é "só via fornecedor"). O case ABecker concluiu "sem API" testando **só REST** — incompleto. **Sempre testar SOAP/ASMX antes de concluir inviável.**
- **Pitch resultante:** oferecer **integração WhatsApp ⇄ ERP** como serviço principal (lead do WhatsApp vira prospect no Vimob via `InsereProspect`; consulta de disponibilidade/preço em tempo real; status de proposta/crédito) — valor muito maior que redesign, e a porta já está aberta no servidor do cliente.

## Status do pipeline
- Dossiê criado em `~/prospeccao/dossies/viiv.md` · proposta HTML em `~/prospeccao/emails/viiv-proposta.html` · mensagens em `~/prospeccao/emails/viiv-mensagens.md`
- Status: novo → mapeado · **liderança mapeada** (CEO Tulio + funcionários LinkedIn + formato de e-mail `nome.sobrenome@viivempreendimentos.com.br`) · pendência: personalizar mensagem LinkedIn pro decisor escolhido e enviar
