# Triagem em lote da fila de leads (várias empresas de uma vez)

Padrão validado 03/08/2026: fila com 8+ leads `novo` no `pipeline.csv` e uma campanha
em voo (Viiv). Jean decidiu **não travar a prospecção esperando resposta da campanha** —
segue analisando o resto da fila em paralelo. Regra do usuário: **pipeline nunca para por
um único lead em voo; análise do resto da fila roda simultâneo.**

## Quando usar
- Fila com 3+ empresas `novo`/`mapeado` no pipeline.
- Quer ranquear quem atacar primeiro (quente/médio/frio) sem gastar 1 sessão por empresa.

## Como disparar (delegate_task, paralelo)
- 3 subagentes `leaf`, cada um com **2–3 empresas** (não mais — qualidade vs tempo).
- Cada subagente precisa de **contexto completo e autocontido** (não sabe nada da conversa):
  produto/pitch, o que já foi descoberto em casos anteriores, e o checklist abaixo.
- `context` do subagente deve incluir: (1) o pitch (integração WhatsApp ⇄ ERP sem trocar
  plataforma, Jean é Senior Software Engineer); (2) que portais legados/antigos = dor
  real = lead quente, modernos/responsivos = frio; (3) exemplos de fornecedores já
  mapeados (megaerp.online, portalunsoft.com.br, Quéops, Anapro, Firebase) e o caso que
  achou WSDL SOAP público (Viiv) como gancho factual; (4) "responda em português",
  "web_search/web_extract primeiro, browser só se precisar renderizar JS", limite de tempo.
- `goal` por subagente: lista nominal das empresas com os dados iniciais já conhecidos
  (domínio, cidade, telefone, CNPJ, pista do portal) + o checklist A–E + formato de saída.

## Checklist por empresa (A–E)
- **A) Portal/área do cliente**: achar link no site ("portal do cliente", "2ª via de
  boleto", "área restrita", "consultar lote"). Identificar FORNECEDOR do portal
  (ver `references/portal-providers-br.md`), stack, responsivo?, visual antigo
  ("Windows XP") ou moderno, subdomínio próprio tipo `vendas<empresa>.<fornecedor>.com`.
  Classificar ANTIGO/LEGADO (quente) vs MODERNO/RESPONSIVO (frio).
- **B) API pública exposta**: testar endpoints públicos do ERP/portal — WSDL SOAP
  (`wsportalvendas.asmx?WSDL`, `servico.asmx`), REST/ODATA, swagger. Se achar, URL exata.
- **C) Decisores**: CEO/diretores/financeiro/novos negócios com perfil LinkedIn (URL
  completa); inferir formato e-mail `nome.sobrenome@dominio` se houver exemplo público.
- **D) Canais oficiais**: telefone, WhatsApp, e-mail, redes.
- **E) Fatos interessantes**: porte, nº de loteamentos/empreendimentos, grupo econômico,
  CNPJ, diferencial — qualquer ângulo de abordagem.

## Formato de saída exigido por empresa
```
- Nome (dominio)
- Fingerprint portal: fornecedor | stack | ANTIGO ou MODERNO (com evidência)
- API exposta: URL ou 'não encontrada'
- Decisor: nome | cargo | LinkedIn | e-mail inferido
- Canais: tel/whats/email
- Achados interessantes (2-3 bullets)
- Classificação final: QUENTE / MÉDIO / FRIO
```

## Depois que os subagentes voltam
1. Consolidar em um **ranqueamento** QUENTE → MÉDIO → FRIO (portais legados primeiro).
2. Atualizar `pipeline.csv` (status `mapeado`, `observacoes` com o achado-chave: fornecedor,
   API exposta, decisor).
3. **Apresentar o ranqueamento ao Jean e deixar ele decidir o destino** (não executar sozinho).
   Padrão dele validado 03/08/2026: **descartar FRIOS** (status `descartado`), deixar MÉDIOS
   descansando como `aguardando` até ele voltar a mencionar, e mandar **verificar os QUENTES**
   (`quente`).
4. **Verificação dos QUENTES antes de abordar**: re-confirmar com ferramentas próprias
   (curl + web_search) o que o subagente reportou — API exposta (baixar SOAP WSDL e listar
   operações; Swagger e listar paths), fingerprint do portal, decisores no LinkedIn, CNPJ,
   reputação (Reclame Aqui). Não confiar no resumo do subagente como fato (self-report).
   Marcar `observacoes` com `VERIFICADO <data>: ...`.
5. Sugerir próximo alvo ao Jean (não executar a venda sozinho) — topo da lista quente verificada.
6. Achados de fornecedor/stack novos → atualizar `references/portal-providers-br.md`
   (tabela de fornecedores + fila de leads).

## Quando subagente falha (HTTP 503 / capacity) — recuperar dos live transcripts
Nem todo subagente entrega resumo final: o provedor pode responder
`HTTP 503: Structurally heavy chat request capacity busy` após 3 retries e o
subagente fecha `status=completed` SEM summary (visto 03/08/2026: 2 de 3 falharam,
só 1 entregou resumo). Os achados NÃO estão perdidos — cada subagente grava um
**live transcript** completo (`~/.hermes/cache/delegation/live/<delegation_id>/task-<n>.log`)
com todas as tool calls e resultados. Recuperar:
1. `tail -c 4000` em cada `task-*.log` — o fim contém o último resultado antes da falha.
2. `search_files` no log por `assistant|`/`think` (decisões do subagente) e
   `result (web_extract|terminal|web_search|browser_console)` (dados brutos: URLs,
   fingerprints, 200/404, stacks).
3. Completar lacunas (decisores, canais, fornecedor de portal não resolvido) com
   buscas direcionadas suas (`web_search`/`browser`) em vez de redelegar tudo.
4. Não assumir que o batch terminou `completed` = todos os dados presentes: conferir
   se o corpo do resultado traz `[SUMMARY TRUNCATED]` ou erro antes do resumo.
