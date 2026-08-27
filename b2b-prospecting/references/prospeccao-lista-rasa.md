# Prospecção em duas fases (lista-rasa → escolha → enriquecer depois)

Cadência que o Jean prefere para retomar prospecção a frio (validado 11/08/2026). Diferente do
`engatilhado-hunting` (caçada ativa com scoring) e da `triagem em lote` (enriquecimento paralelo
imediato), aqui o Jean quer **ver opções primeiro** e decidir antes do trabalho pesado.

## Quando usar
- Retomar prospecção depois de parada, ou explorar um ramo novo.
- Jean pede "só traz uma lista massa pra eu ver aí depois a gente escolhe quais pegar".
- Ele explicitamente NÃO quer aprofundamento de cara ("não aprofunde muito já de cara").

## Fase 1 — lista rasa (sem dossiê)
1. `web_search` por nicho + cidade/ramo (ex.: "contador autônomo pequeno cidade interior WhatsApp").
2. Coletar candidatos como **bloco de contato** (formato da skill): nome, ramo, cidade, canal
   (WA/tel/e-mail/site), e o **gancho de serviço** (gestão docs / automação WA / landing / GMB).
3. **Filtrar os gigantes**: excluir contabilidades online grandes (Qipu, Senhor Contábil,
   Contabilivre, Contabilizei) — já digitalizadas não são alvo.
4. Salvar em `~/prospeccao/leads-<nicho>-<YYYY-MM-DD>.md` (referência futura).
5. **Não** abrir dossiê, **não** fingerprint, **não** mapear decisor nesta fase.

## Fase 2 — Jean escolhe e a gente enriquece (depois)
- Jean aponta nicho/empresas → montar dossiê real (decisor, canais confirmados, GMB, fingerprint)
  + ranquear com scoring (`engatilhado-hunting.md`).
- **Registrar no pipeline.csv** as escolhidas com status `novo`.
  - ⚠️ `scripts/atualizar_pipeline.py` só faz **upsert de existentes** — NÃO cria linhas novas.
    Para adicionar leads novas, usar `scripts/adicionar_leads.py --file leads.json`
    (preserva CRLF/13 colunas/backup + deduplica por `id`; `atualizar_pipeline.py` só faz upsert).
    Ver `pipeline-csv-edicao.md`.
- **Agendar lembrete** de enriquecimento: cron `no_agent` com script `.sh` que imprime a lista +
  gatilho. Usar timestamp ISO `YYYY-MM-DDTHH:MM:SS` em **UTC** (BRT = UTC−3). One-shot NÃO aceita
  horário no passado — se o relógio do servidor já passou, usar o próximo dia útil.

## Filtro de prioridade (dica)
Priorizar leads que **já usam WhatsApp mas na mão** (ex.: post "atendemos 24h no WA",
"criamos grupo de WA por cliente") — a dor de escala está na cara, o gancho de automação é direto.

## Exemplo real (11/08)
- Nicho escolhido: **contabilidade** (autônomos/escritórios pequenos).
- 11 leads salvas em `leads-contabilidade-2026-08-11.md` + registradas no pipeline.
- Lembrete `no_agent` agendado para o dia seguinte trazendo a lista.
