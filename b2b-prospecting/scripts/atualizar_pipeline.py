#!/usr/bin/env python3
"""Atualiza linhas do pipeline.csv de forma segura (CSV com CRLF).
Uso: python3 atualizar_pipeline.py <id> "<campo>=<valor>" ["<campo2>=<valor2>"...]
Campos válidos: empresa, dominio, setor, cidade, contato_principal, cargo, canal,
status, data_prospeccao, dossie_path, observacoes, score_quente
Faz backup automático em pipeline.csv.bak antes de escrever.
Ver referência: references/pipeline-csv-edicao.md (por que nunca usar join manual).
"""
import csv
import shutil
import sys
import os

PIPELINE = os.path.expanduser("~/prospeccao/pipeline.csv")
CAMPOS = {"empresa","dominio","setor","cidade","contato_principal","cargo","canal",
          "status","data_prospeccao","dossie_path","observacoes","score_quente"}

def main():
    if len(sys.argv) < 3:
        print("uso: atualizar_pipeline.py <id> campo=valor [campo2=valor2...]")
        sys.exit(1)
    alvo = sys.argv[1].upper()
    updates = {}
    for a in sys.argv[2:]:
        if "=" not in a:
            print(f"⚠️ ignora '{a}' (sem =)")
            continue
        k, v = a.split("=", 1)
        k = k.strip()
        if k not in CAMPOS:
            print(f"⚠️ campo inválido: {k}")
            continue
        updates[k] = v

    with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    header = list(rows[0].keys())

    achou = False
    for r in rows:
        if (r.get("id") or "").upper() == alvo:
            for k, v in updates.items():
                r[k] = v
            achou = True
            break
    if not achou:
        print(f"❌ empresa {alvo} não encontrada")
        sys.exit(2)

    shutil.copy(PIPELINE, PIPELINE + ".bak")
    with open(PIPELINE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\r\n",
                           quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)

    # validação: todas as linhas com o mesmo nº de colunas
    with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
        val = list(csv.reader(f))
    ncols = len(val[0])
    bad = [i for i, l in enumerate(val, 1) if len(l) != ncols]
    if bad:
        print(f"❌ VALIDAÇÃO FALHOU: linhas {bad} com nº de colunas errado")
        sys.exit(3)
    print(f"✅ {alvo} atualizado ({len(updates)} campos). Backup em pipeline.csv.bak. {len(val)-1} linhas válidas.")

if __name__ == "__main__":
    main()
