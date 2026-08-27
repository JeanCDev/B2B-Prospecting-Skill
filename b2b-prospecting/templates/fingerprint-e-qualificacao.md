# Fingerprint → Qualificação de leads

## Regra de decisão — quando prosseguir com prospeccão

### 1️⃣ Avaliar stack do portal / site do cliente
- **Stack moderna** (Bootstrap 4+, viewport, CSS custom, sem `<table>`) → Potencial 🔴 BAIXO
- **Stack legada** (ASP.NET WebForms, muitas `<table>`, sem viewport) → Potencial 🟢 QUENTE

### 2️⃣ Marcar prioridade imediatamente
- `Potencial: 🟢/🟡/🔴` + `Prioridade: alta/média/baixa`
- **Razão:** não gastar esforço em leads frios antes de mapear decisores

### 3️⃣ Se quente: proceder com mapeamento de liderança
- CNPJ → diretórios públicos (cnpj.biz, econodata, mestregeo)
- LinkedIn → quadro de decisores
- Formato de e-mail → inferência a partir de um exemplo público

### 4️⃣ Validar integração viável
- **Sempre testar SOAP/ASMX**, não só REST
- Descobrir credenciais/cadastros necessários (integração realmente viável?)
- Documentar prova de conceito (curl/Postman)

---

## Como achar contatos sem página /contato/

| Método | Utilidade |
|--------|-----------|
| Rodapé (footer regex) | Telefones, WhatsApp, CNPJ, redes |
| LGPD/Privacidade | Email institucional (domínio corporativo) |
| robots.txt + sitemap | Inventário de páginas (áreas reais) |
| CNPJ diretório público | Quadro societário + diretor |
| LinkedIn web_search | Perfis de decisores |

**Regra:** Se e-mail público não existe, usar WhatsApp/LinkedIn como canais (não travar).

---

## Padrão de decisores para priorizar contato

1. **CEO/Dono** — decisor final de tecnologia
2. **Finanças/Novos Negócios** — abertos a investimento
3. **Marketing** — melhor porta técnica (entende valor)
4. **Central de Vendas** — canal de resposta direto
