# Extrair a API real de um SPA (React/Vite) pelo bundle

Quando o site-alvo (ou o PRÓPRIO produto do Jean, ex.: Organizee) é uma SPA, a API
REST fica escondida no JS minificado — `curl` no HTML só devolve um shell de `<div id="root">`.
Esta receita mapeia a superfície real da API **sem precisar de auth** (os assets são públicos),
e só depois tenta chamadas autenticadas. Usada em 24/08/2026 para mapear `organizee-v2.up.railway.app`.

## Passo 1 — pegar o shell e achar o bundle
```bash
cd /tmp
curl -s -m 20 -i https://SITE/ -o idx.html -w "HTTP %{http_code}\n"
# no idx.html procure: <script type="module" crossorigin src="/assets/index-XXXX.js">
```
O `src` aponta o bundle. Baixe-o:
```bash
curl -s -m 30 https://SITE/assets/index-XXXX.js -o bundle.js -w "HTTP %{http_code} size=%{size_download}\n"
```

## Passo 2 — base da API e paths literais
```bash
grep -oE "baseURL:\"[^\"]+\"" bundle.js                  # ex.: baseURL:"/api"
grep -oE "/api/[a-zA-Z0-9._/-]+" bundle.js | sort -u     # endpoints literais
grep -oE "/api/[a-zA-Z0-9._/-]*\\\$\{[a-zA-Z0-9_]+\}" bundle.js | sort -u  # templates /api/x/${id}
```

## Passo 3 — nomes de recurso concatenados (o SPA monta a URL em runtime)
O minificador quebra strings; caçar por palavras-chave do domínio:
```bash
for k in documents folders forms workflows approvals users tenants settings invites search notifications audit profile dashboard chat; do
  echo "[$k]"; grep -oE "\`?/[a-zA-Z0-9._/-]*${k}[a-zA-Z0-9._/-]*\`?" bundle.js | sort -u | head
done
```

## Passo 4 —Features / stack (prova de capacidades pra o dossiê)
```bash
for k in reactflow openai ocr rag embedding s3 postgres sqlite stripe webhook cron; do
  grep -oi "$k" bundle.js | head -1 | sed "s/^/[x] /"
done
grep -oE "(manual|schedule|webhook|form_submit|document_upload|cron)" bundle.js | sort | uniq -c
grep -oE "(approval|condition|delay|notify|moveDocument|ocr)" bundle.js | sort | uniq -c
```

## Passo 5 — healthcheck sem auth (confirma que o app está no ar)
```bash
curl -s -m 15 https://SITE/api/health        # {"status":"ok"}  (sem token)
```

## Passo 6 — auth (só se precisar de dados reais do tenant)
- Pegue o `access_token` do localStorage / aba Network **depois de logar** e use:
  `curl -H "Authorization: Bearer $TOK" https://SITE/api/...`
- **PITFALL (observado 24/08):** token colado de URL pode ter **expiração curta (~2 min)**. Extraia
  os assets estáticos (passos 1–4) ANTES de gastar o token — eles não expiram.
- O `POST /api/auth/refresh` exige o **cookie de refresh httpOnly** (vem só no login), NÃO o access
  token. Sem esse cookie, não dá pra renovar sozinho — peça um token novo ao Jean se expirar.
- **NUNCA invente respostas de API** se a chamada autenticada falhar por token vencido: diga o limite
  e peça token novo. A superfície mapeada nos passos 1–4 já é entrega real.

## Decodar JWT (claims, só payload, sem verificar assinatura)
```python
import base64,json
tok="<token>"
p=tok.split('.')[1]; p+='='*(-len(p)%4)
print(json.dumps(json.loads(base64.urlsafe_b64decode(p)),indent=2,ensure_ascii=False))
```
Revela `role`, `tenant_id`, `exp` (validade) — útil pra confirmar papéis (admin/owner/member/readonly).
