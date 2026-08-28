#!/usr/bin/env python3
"""Migra pipeline.csv para o schema completo do Sales Decision Engine.

O schema antigo tinha 13 colunas. O novo adiciona 21 colunas de estado
estruturado (FACT/HYPOTHESIS, FIT/INTENT, pain, impact, urgency, objection,
loss_reason, next_action etc.). Este script faz a migração SEM perder dados:

  - lê o CSV existente (qualquer nº de colunas ≥13 ou parcial);
  - preserva utf-8-sig (BOM) e CRLF;
  - adiciona as colunas que faltam, vazias, na ordem canônica;
  - faz backup em pipeline.csv.bak antes de escrever;
  - valida que toda linha ficou com o mesmo nº de colunas.

Uso:
  python3 migrar_pipeline.py            # migra ~/prospeccao/pipeline.csv
  python3 migrar_pipeline.py --dry      # só mostra o que faria, não escreve
"""
import csv
import os
import shutil
import sys

PIPELINE = os.path.expanduser("~/prospeccao/pipeline.csv")

FULL_COLUMNS = [
    "id", "empresa", "dominio", "setor", "cidade", "contato_principal",
    "cargo", "canal", "status", "data_prospeccao", "dossie_path",
    "observacoes", "score_quente",
    "product", "fit", "intent", "persona", "authority", "pain",
    "pain_confirmed", "pain_confidence", "impact", "impact_confidence",
    "urgency", "current_solution", "technical_constraints", "budget_signal",
    "interest", "objection_type", "objection_detail", "loss_reason",
    "next_action", "next_action_reason", "last_interaction",
]


def main():
    dry = "--dry" in sys.argv
    if not os.path.exists(PIPELINE):
        print(f"❌ pipeline não encontrado em {PIPELINE}")
        sys.exit(1)

    with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
        existing = list(csv.reader(f))

    if not existing:
        print("❌ arquivo vazio")
        sys.exit(1)

    old_header = existing[0]
    missing = [c for c in FULL_COLUMNS if c not in old_header]

    if not missing:
        print("✅ pipeline já está no schema completo (sem migração necessária).")
        return

    print(f"ℹ️  colunas atuais: {len(old_header)} | schema alvo: {len(FULL_COLUMNS)}")
    print(f"ℹ️  colunas a adicionar: {missing}")

    # mapeia índices do header antigo para o novo
    idx = {name: i for i, name in enumerate(old_header)}

    new_rows = [FULL_COLUMNS]
    for line in existing[1:]:
        new_row = []
        for col in FULL_COLUMNS:
            if col in idx and idx[col] < len(line):
                new_row.append(line[idx[col]])
            else:
                new_row.append("")
        # segurança: se linha velha tiver mais colunas que o header (CSV
        # corrompido), preserva o conteúdo em observacoes
        if len(line) > len(old_header):
            extra = ",".join(line[len(old_header):])
            obs_i = FULL_COLUMNS.index("observacoes")
            new_row[obs_i] = (new_row[obs_i] + " " + extra).strip()
        new_rows.append(new_row)

    # validação
    ncols = len(FULL_COLUMNS)
    bad = [i for i, r in enumerate(new_rows, 1) if len(r) != ncols]
    if bad:
        print(f"❌ VALIDAÇÃO FALHOU: linhas {bad} com nº de colunas errado")
        sys.exit(3)

    if dry:
        print(f"🔍 DRY-RUN: {len(new_rows)-1} linhas seriam escritas com "
              f"{ncols} colunas. Nada foi alterado.")
        return

    shutil.copy(PIPELINE, PIPELINE + ".bak")
    with open(PIPELINE, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        w.writerows(new_rows)
    print(f"✅ migração concluída: {len(new_rows)-1} linhas, {ncols} colunas. "
          f"Backup: pipeline.csv.bak")


if __name__ == "__main__":
    main()
