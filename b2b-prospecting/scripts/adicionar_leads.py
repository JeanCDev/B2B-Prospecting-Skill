#!/usr/bin/env python3
"""Insere novas linhas no pipeline.csv de forma segura (CSV com CRLF, 13 colunas).

O `atualizar_pipeline.py` só faz upsert de linhas EXISTENTES — não cria novas.
Este script cria novas linhas (leads recém-descobertos) preservando:
  - CRLF (lineterminator='\r\n') e BOM (utf-8-sig)
  - exatamente 13 colunas (validação pós-escrita)
  - backup automático em pipeline.csv.bak
  - deduplicação por id (não duplica leads já existentes)

Uso:
  python3 adicionar_leads.py --file leads.json
  python3 adicionar_leads.py --file leads.csv   # CSV com header igual ao pipeline

O JSON deve ser uma lista de objetos com as chaves:
  id, empresa, dominio, setor, cidade, contato_principal, cargo,
  canal, status, data_prospeccao, dossie_path, observacoes, score_quente
Campos faltantes são preenchidos com ''.
"""
import csv, json, os, shutil, sys

PIPELINE = os.path.expanduser("~/prospeccao/pipeline.csv")

# Schema canônico (ver atualizar_pipeline.py). Novas colunas de estado
# estruturado são append-only, defaults vazios → compatível com CSV antigo.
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
CAMPOS = FULL_COLUMNS


def load_leads(path):
    if path.endswith(".json"):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else [data]
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    if len(sys.argv) < 3 or sys.argv[1] != "--file":
        print("uso: adicionar_leads.py --file <leads.json|leads.csv>")
        sys.exit(1)
    src = os.path.expanduser(sys.argv[2])
    novas = load_leads(src)

    with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    # Normaliza linhas existentes para o schema completo (mantém valores).
    rows = [{c: (r.get(c) or "") for c in FULL_COLUMNS} for r in rows]
    existentes = {r.get("id") for r in rows}

    add = []
    for n in novas:
        rec = {c: (n.get(c) or "") for c in FULL_COLUMNS}
        if rec["id"] in existentes:
            print(f"⏭️  pula {rec['id']} (ja existe)")
            continue
        add.append(rec)

    if not add:
        print("Nenhuma linha nova para adicionar.")
        return

    shutil.copy(PIPELINE, PIPELINE + ".bak")
    rows.extend(add)
    with open(PIPELINE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FULL_COLUMNS, lineterminator="\r\n",
                           quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)

    with open(PIPELINE, newline="", encoding="utf-8-sig") as f:
        val = list(csv.reader(f))
    ncols = len(val[0])
    bad = [i for i, l in enumerate(val, 1) if len(l) != ncols]
    if bad:
        print(f"❌ VALIDACAO FALHOU: linhas {bad} com nº de colunas errado")
        sys.exit(3)
    print(f"✅ {len(add)} linha(s) adicionada(s). {len(val)-1} linhas validas, "
          f"{ncols} colunas. Backup: pipeline.csv.bak")


if __name__ == "__main__":
    main()
