# Investigar se o prospect JÁ TEM automação de WhatsApp (antes de vender "conecto seu sistema")

Objetivo: antes de fazer o pitch "conecto seu sistema/portal ao WhatsApp", verificar se a empresa **já tem automação** e em qual ponta. O erro clássico é o prospect responder "**já temos automação**" e a conversa morrer. Se ele já tem na ponta vendas mas não no pós-venda, o pitch **reposiciona para a lacuna** — e o fato de já pagar por automação vira prova de orçamento e cultura pra camada seguinte.

## Checklist de sinais (do mais barato ao mais caro)

1. **Página de contato do site** — procurar "CHAT", "WHATSAPP", formulário que "conecta pelo WhatsApp", botões flutuantes de WhatsApp. Anotar o número.
2. **HTML do site** (baixar com `curl -s URL -o /tmp/x.html`, depois `search_files` no arquivo):
   - Links `wa.me`, `api.whatsapp.com`, `whatsapp.com/send`
   - Scripts/widgets de chat: `chat-popup-link.js`, `form-submit-redirect.js`, intercom, zendesk, tawk, crisp, tidio, manychat, blip, landbot, gupshup, zenvia, twilio
   - **Scripts custom do tema** (`wp-content/themes/<tema>-child/*.js`) — revelam o comportamento real do botão "Chat" e do redirect de formulários
3. **Subdomínios white-label de CRM/chat** — testar `https://<empresa>.<fornecedor>.com.br`:
   - **Hypnobox** (CRM imobiliário c/ WhatsApp): `<empresa>.hypnobox.com.br`
   - Sinal de instância ATIVA: headers/CSP com websockets (`socket-2.hypnobox.com.br`, `api.chatbox.hypnobox.com.br`, `core-crm.hypnobox.com.br`), e até `voice-app.zenvia.com` (voice/WhatsApp via Zenvia)
4. **Postagens do fornecedor sobre o cliente** — `web_search "\"<empresa>\" \"<fornecedor>\""` (LinkedIn/Facebook/IG). Ex.: Hypnobox postou "Hypnobox + Senior na Exto Incorporadora" + evento de IA com a força de vendas + "estender a parceria" → confirma stack (CRM + ERP) e relação ativa. Os contatos do fornecedor citados (ex.: Fabiane Potenza, Thiago Bussab) são warm-references em potencial.
5. **ERP/portal white-label — infra de chatbot do fornecedor**: no portal do cliente (ex.: VMulti/Multidados) procurar `/wchat/`, `chatbots.js`, `wa_chatbox.css`, módulo `Chatbots->getConversations`, agente `chatbotservicedesk`. ⚠️ Infra existir ≠ cliente usar: se exige login (endpoint interno), é capacidade do fornecedor, não adoção do cliente.
6. **Reclame Aqui** — as reclamações revelam os canais REAIS e a dor:
   - "corretores me chamando no whatsapp" → usam WhatsApp na abordagem comercial
   - FAQ oficial ("abra chamado, acompanhe por e-mail, SLA 24h úteis") → pós-venda SEM WhatsApp
   - Categorias (assistência técnica, 2ª via de boleto, entrega de chaves, barulho de obra) → o que o pós-venda vive atendendo

## Leitura / reposicionamento do pitch

Montar a matriz **Vendas × Pós-venda** e apresentá-la ao Jean:

| | Vendas/leads | Pós-venda |
|---|---|---|
| WhatsApp | automatizado (CRM+ERP) | manual / não tem |
| Canal atual | CRM moderno | e-mail com SLA 24h |
| Reclame Aqui | — | N reclamações, resolve X% |

- **Vendas automatizado + pós-venda manual** → pitch: "vocês já automatizaram as vendas com <CRM> — ótima escolha. Mas o pós-venda (N reclamações no RA, SLA por e-mail, portal legado) segue manual. Conecto o WhatsApp ao mesmo ERP/portal pra resolver boleto, status de obra, 2ª via e ocorrência na hora, com dados reais."
- **Objeção prevista "já temos automação"** → resposta: <CRM> é CRM de vendas/leads; a camada de **autoatendimento pós-venda data-driven** (dados do ERP direto no WhatsApp) não existe nele.

## Pitfall técnico (Hermes): grep de HTML baixado
Comandos `curl ... | grep -ioE "regex com classe [^...] e quantificador {n,m}"` podem ser **BLOQUEADOS pelo hardline do terminal**. Padrão que funciona: `curl -s URL -o /tmp/arquivo.html` (comando simples) e depois usar a ferramenta **`search_files`** (busca de conteúdo por regex) sobre o arquivo salvo. Conferir com `wc -c` que o download não veio vazio.

## Exemplo real (Exto, 04/08/2026) — caso de referência
- Site: botão "Chat" abre popup `exto.hypnobox.com.br/?controle=Atendimento` (via `chat-popup-link.js`); formulários redirecionam pra `api.whatsapp.com` (via `form-submit-redirect.js`)
- Subdomínio `exto.hypnobox.com.br` = instância Hypnobox completa (CSP com websockets + voice-app.zenvia.com)
- LinkedIn Hypnobox: "Hypnobox + Senior na Exto Incorporadora" + evento de IA + "estender a parceria"
- Portal VMulti: `/wchat/` + `chatbots.js` + `wa_chatbox.css` → infra chatbot do fornecedor (uso interno)
- Reclame Aqui: 46 reclamações, reputação "Regular", resolve 62,5%, FAQ = e-mail com SLA 24h úteis → pós-venda manual
- **Conclusão**: já têm automação de vendas (Hypnobox+Senior) → pitch original "conectar WhatsApp ao sistema" descartado; reposicionado para **pós-venda data-driven no WhatsApp**. Dossiê ganhou seções "4c. Automação WhatsApp EXISTENTE" e "4d. LACUNA pós-venda".
