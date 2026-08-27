# Edição segura do pipeline.csv (CRLF + células com vírgula)

> 💾 **Pronto-para-usar**: `scripts/atualizar_pipeline.py` do skill encapsula o padrão seguro
> abaixo (backup automático `.bak` + `csv.DictWriter` com `QUOTE_MINIMAL` + validação de
> nº de colunas). Uso: `python3 ~/.hermes/skills/business/b2b-prospecting/scripts/atualizar_pipeline.py <ID> "campo=valor" ...`.
> Para múltiplas empresas, chamar uma vez por ID (cada chamada cria backup).

O `~/prospeccao/pipeline.csv` tem 13 colunas e é salvo em **CRLF** (`\r\n`), com a coluna
`observacoes` (índice 11) frequentemente contendo **vírgulas** e barras `|`. Editá-lo com
ferramentas que ignoram escaping corrompe o arquivo inteiro.

## ⚠️ PITFALL (ocorrido em 05/08/2026): reescrever com join manual

```python
# ❌ NUNCA FAZER — corrompe:
with open(path, 'wb') as f:
    f.write('\r\n'.join(','.join(cell for cell in r) for r in rows).encode('utf-8'))
```

Isso remove o quoting das células e cada vírgula interna vira separador de coluna. Resultado
real: a linha `Q3` passou de **13 para 25 colunas** (observação espalhada em várias células),
o que desloca tudo depois dela. O `patch` também falha nesse arquivo (CRLF). Usar SEMPRE o
módulo `csv` do Python com `QUOTE_MINIMAL`.

## ✅ Padrão seguro (ler → alterar → escrever)

```python
import csv, io

path = '/home/hermes/prospeccao/pipeline.csv'

# LER: csv.reader lida com quoting/vírgulas corretamente
with open(path, newline='', encoding='utf-8') as f:
    rows = list(csv.reader(f))          # rows[0] = header (13 cols); cada linha = 13 cols

# ALTERAR: indexar por ID (coluna 0, MAIÚSCULAS)
for row in rows:
    if row and row[0].upper() == 'JVF':
        row[5] = 'Novo contato'          # ex.: contato_principal
        row[11] = 'Observação com vírgulas, e mais, e mais'   # OK, csv.writer escapa
        row[12] = '85 MUITO QUENTE'

# ESCREVER: csv.writer com QUOTE_MINIMAL + lineterminator CRLF
out = io.StringIO()
w = csv.writer(out, quoting=csv.QUOTE_MINIMAL, lineterminator='\r\n')
w.writerows(rows)
with open(path, 'wb') as f:
    f.write(out.getvalue().encode('utf-8'))
```

## Receita de CORREÇÃO (se o arquivo já foi corrompido)

Células quebradas ainda contêm os dados, só perderam o escaping. Cada linha tinha EXATAMENTE
13 colunas. Reconstruir juntando as colunas extras de volta:

```python
fixed = [rows[0]]
for row in rows[1:]:
    if len(row) == 13:
        fixed.append(row)
    elif len(row) > 13:
        # colunas 0-10 intactas; 11..len-2 = observações (quebradas); len-1 = score_quente
        fixed.append(row[:11] + [','.join(row[11:-1]), row[-1]])
    else:
        print('PROBLEMA len<13:', row[0] if row else '?', len(row))
# depois escrever com csv.writer QUOTE_MINIMAL + CRLF (padrão acima)
```

**Validação pós-escrita** (sempre rodar):

```python
import csv
with open(path, newline='', encoding='utf-8') as f:
    rows = list(csv.reader(f))
bad = [r[0] for r in rows[1:] if len(r) != 13]
print('linhas com !=13 colunas:', bad if bad else 'nenhuma')
print('total linhas:', len(rows))        # inclui header; esperado 20 (19 empresas + header)
```

- Se `bad` não é vazio, a edição/correção falhou — refazer antes de continuar.
- Conferir visualmente 1–2 linhas ricas (ex.: `EXTO`, `Q3`) no início e no fim da observação.
- **Backup antes de editar**: `cp pipeline.csv pipeline.csv.bak` — barato e evita re-trabalho
  de reconstrução.
