# Caso Domma Incorporadora — lead DESQUALIFICADO pelo fingerprint

Contra-exemplo ao caso ABecker: mostra que **nem toda empresa com "área do cliente" é um lead quente**. O fingerprint do portal decide.

## Empresa
- **Domma Incorporadora** — dommainc.com.br (Rio de Janeiro/RJ), incorporadora imobiliária, CNPJ 41.014.118/0001-56.
- E-mail: contato@dommainc.com.br · Tel: (21) 2466-XXXX.

## Fingerprint
- **Site institucional**: WordPress (`wp-content` presente), título "Home - Domma Incorporadora".
- **Portal / área do cliente**: `https://cliente.portalunsoft.com.br/donna` → **white-label da Universal Software** (portalunsoft.com.br).
  - Stack via `browser_console`: **Bootstrap 4.5** (`bootstrap450/css/bootstrap.min.css`), jQuery + mask, CSS custom, fontes Inter/Sora.
  - `meta viewport` **presente** ✅ · 0 `<table>` · login limpo ("Acompanhe sua locação ou venda sem sair de casa").
  - **Portal moderno e responsivo** — NÃO tem o problema "Windows XP" da ABecker.

## Decisão
- **Potencial de intervenção: 🔴 BAIXO** — o portal já é mobile-friendly; não há dor visual pra vender.
- Único gancho real: **landing page WordPress** (redesign + SEO), sem prometer mexer no portal.
- **Prioridade: baixa** — deixar na fila; focar em leads cujo portal tenha stack antiga.

## Lição generalizável
O fingerprint serve para **DOIS** propósitos:
1. Encontrar o ângulo do pitch (stack antiga → "seu portal parece Windows XP");
2. **Descartar leads sem o problema** (stack moderna → não gastar esforço).

Marcar `Potencial de intervenção: 🟢/🟡/🔴` e `Prioridade` no dossiê logo no fingerprint, antes de investir em mapear decisores e escrever mensagens.

## Exemplos de stack que indicam lead quente vs frio
| Stack do portal | Verdict |
|---|---|
| ASP.NET WebForms (`WebResource.axd`, `__VIEWSTATE`, `DXR.axd`/DevExpress, `App_Themes/`), muitas `<table>`, sem viewport | 🔥 **QUENTE** — Windows XP (caso ABecker / ERP MEGA Senior) |
| Bootstrap 4/5, viewport presente, 0 tabelas, CSS custom, login moderno | ❄️ **FRIO** — já é responsivo (caso Domma / Universal Software) |
