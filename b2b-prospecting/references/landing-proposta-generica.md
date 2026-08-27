Landing page proposta genérica (Solanis ⇄ WhatsApp)

Padrão validado 03/08/2026 e **reestilizado em 17/08/2026 para a identidade visual da Solanis** (produto que o Jean vende — ver seção "POSICIONAMENTO DO PRODUTO" na SKILL.md). Quando Jean pedir
"criar landing page proposta genérica" / "página estática para vender integração",
reproduzir este modelo. Servir também como base para **variante por setor**
(loteadora, imobiliária, alto ticket) trocando bloco "Para quem" exemplos.

**Identidade visual (desde 17/08):** tema escuro espacial da Solanis — fundo `#05080F`,
superfícies `#0D1524`, texto `#E9F1FB`, acento celeste `#5DB9F3`; fontes Instrument Serif
(títulos) + Instrument Sans (corpo) + JetBrains Mono (detalhes). Logos de cliente na
seção `id="clientes"` em branco monocromático (`filter:grayscale(1) brightness(0) invert(1);opacity:.92`),
exceto o Positivo (versão light, sem filtro). Copiar o estilo do solanis.ai, não inventar paleta.

## Arquivo canônico

- `~/prospeccao/landing/crm.html` landing completa (standalone,
  CSS embutido, zero dependências externas, ~14 KB). Copiar como ponto partida.
  (renomeado de `integrar-crm-whatsapp.html` em 03/08 p/ o link curto).
- **Publicada em** `https://twogetherapp.cloud/crm/` (pasta `/var/www/html/crm/`).
  **Usar SEMPRE o link curto** em mensagens (cabe em convite LinkedIn ≤200 chars;
  25 chars vs 42 do nome longo). Deploy/rename: ver skill `vps-static-site` →
  `references/landing-page-crm-b2b.md`.
- Convenção nome:`~/prospeccao/landing/<foco>-<setor>.html`(ex.:`landing-loteadoras.html`).

## Estrutura (8 blocos)

1. **Header fixo** (sticky): logo + nav âncora (Problema/Como funciona/Benefícios) + botão "Falar comigo".
2. **Hero**: badge ("100% personalizada") + H1 com gancho de resultado + subtítulo + 2 CTAs + 3 stats + **mockup de conversa WhatsApp num smartphone** (cliente ↔ bot respondendo com dado real do sistema).
3. **Problema**: 3 cards de dor (demora p/ responder, digitação infinita, informação espalhada).
4. **Como funciona**: 3 passos numerados (Mapeamento → Integração → Aprimoramento contínuo).
5. **Benefícios**: 6 cards (resposta 24/7, mais vendas, zero retrabalho, toque humano, seus dados, fidelização).
6. **Para quem**: 3 cards de setor (loteadoras/incorporadoras, imobiliárias, vendas alto ticket).
7. **CTA final**: fundo gradiente verde, botão WhatsApp com **deep-link para o número do Jean** + texto pré-preenchido na voz do prospect → Jean (ver pitfall de direção abaixo) + e-mail `jean@twogetherapp.cloud`.
8. **Footer**: identidade + contato.

## Regras de copy (reusam o pitch da skill)

- **Sem jargão técnico** (SOAP/REST/API): falar em resultado ("resposta na hora",
  "leads registrados sozinhos", "sem trocar de plataforma").
- **Exemplos concretos** mesmo sendo genérica (ex.: "3 lotes disponíveis a partir de R$ 189 mil")
  mostram o formato sem prender a um setor.
- Posicionar como **100% personalizada** (≠ robô de prateleira) e **consultivo**
  ("me conte como funciona seu atendimento hoje").
- **CTA WhatsApp**: `https://wa.me/5547984952690?text=<urlencoded>` — número do JEAN,
  texto escrito **na voz do prospect chamando o Jean** (ex.: "Olá Jean! Vi sua landing..."). NUNCA apontar pro número do prospect.

## Preview/verificação

- Browser **bloqueia `file://`** (endereço privado). Para visualizar: subir servidor local
  e navegar em `http://127.0.0.1:<porta>/<arquivo>.html`:
  ```bash
  cd ~/prospeccao/landing && python3 -m http.server 8899 --bind 127.0.0.1   # background
  ```
- **Verificação sem visão** (modelo atual sem suporte a imagem): usar `browser_console`
  com JS para checar seções renderizadas, altura do documento, links (contar falsos
  positivos: `mailto:` é link válido, não "broken"), mockup `.phone` presente.
- Screenshot gerado fica em `~/.hermes/cache/screenshots/browser_screenshot_*.png` —
  compartilhar com o Jean via `MEDIA:<path>`.

## Variação útil

- **Formulário de captura** (nome/WhatsApp) em vez de só CTA direto — quando o objetivo
  for gerar leads próprios, não apenas agendar conversa.
- **Foco setor único**: hero e bloco "Para quem" específicos (ex.: loteadora com
  disponibilidade de lote + análise de crédito no WhatsApp).
