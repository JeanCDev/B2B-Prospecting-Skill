# Solanis.ai — extração de assets e estilo (17/08/2026)

Referência para manter a landing `crm.html` e os textos de prospecção alinhados ao
produto que o Jean vende (Solanis / Orbit). Usar quando editar a landing ou gerar
material de prospecção.

## Paleta e tipografia (extraídas do próprio site via browser_console)

- Fundo: `rgb(5,8,15)` = `#05080F` (quase preto azulado)
- Superfícies/cards: `rgb(13,21,36)` = `#0D1524`
- Texto: `rgb(233,241,251)` = `#E9F1FB`
- Acento: `rgb(93,185,243)` = `#5DB9F3` (azul celeste "galáxia")
- Fontes (Google Fonts): **Instrument Serif** (títulos display), **Instrument Sans**
  (corpo), **JetBrains Mono** (detalhes/kicker)
- Estilo: espaço/galáxia, minimalista, H1 serifada gigante

Copiar ESSA paleta nas landing variants — não inventar verde/cores próprias.

## Como baixar os logos de cliente do solanis.ai (PITFALLS REAIS)

O site serve alguns paths como **HTML (SPA redirect), não imagem**. Regras validadas:

1. **curl precisa de User-Agent + `-L` (seguir redirect):** sem isso, baixa
   "Redirecting...\n" (15 bytes) em vez da imagem.
   ```bash
   cd ~/prospeccao/landing/logos
   for l in positivo-light experienceai pichau rhbrasil multipedidos leiloesdobrasil prosperium keysinvestimentos pingo; do
     curl -sL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \
       "https://solanis.ai/logos/$l.svg" -o "$l.svg"
   done
   ```
2. **`experienceai.svg` NÃO é imagem** — o servidor devolve uma página HTML
   (`<!DOCTYPE html>`). Usar o **PNG**: `https://solanis.ai/logos/experienceai.png`
   (900x239, PNG válido). Validar antes de publicar: `file experienceai.svg` deve
   dizer "SVG" ou "HTML document" — se for HTML, trocar por `.png`.
3. **Logos em fundo escuro precisam de filtro monocromático** (senão somem/apagam):
   inspecionado no próprio site, todos os logos usam:
   `filter:grayscale(1) brightness(0) invert(1); opacity:.92`
   Exceto o **Positivo** (`positivo-light.svg`) que já é versão clara -> `filter:none`.
   Aplicar filtro no CSS e `filter:none` na classe `.positivo`.

## Textos/argumentos da Solanis (usar nos pitches)

- "Libere seu tempo pra fazer o que só você pode fazer"
- "Inteligência artificial sob medida para devolver tempo às pessoas"
- "Orbit by Solanis — plataforma multiagentes de atendimento (LangChain/LangGraph):
  varios agentes em volta do mesmo atendimento, cada um com uma funcao"
- Dois formatos: **IA sob demanda** (traz o gargalo -> devolve sistema que roda sozinho
  e conversa com o que ja usa) e **Consultoria** (diz o que vale a pena construir).
- Clientes reais (prova social): Positivo, ExperienceAI, Pichau, RH Brasil, MultiPedidos,
  Leiloes do Brasil, Prosperium, Keys Investimentos, Pingo.
- Gancho WhatsApp/CRM: "conecta o atendimento no WhatsApp da empresa, responde na hora,
  registra lead sozinho, sem trocar de plataforma".

## Verificacao da landing publicada

```bash
curl -s -o /dev/null -w "%{http_code}" https://twogetherapp.cloud/crm/   # espera 200
curl -s -o /dev/null -w "%{http_code}" https://twogetherapp.cloud/crm/logos/<arquivo>
curl -s https://twogetherapp.cloud/crm/ | grep -oE 'id="(clientes|contato)"'
```
Servir local p/ inspecionar: `cd /var/www/html/crm && python3 -m http.server 8899 --bind 127.0.0.1`
(background) e `curl http://127.0.0.1:8899/`. Ver skill `vps-static-site` p/ armadilhas de
permissao (chmod 644) e nginx.
