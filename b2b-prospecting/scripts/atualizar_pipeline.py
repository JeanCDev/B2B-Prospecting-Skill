#!/usr/bin/env python3
"""Atualiza linhas do pipeline.csv de forma segura (CSV com CRLF).
Uso: python3 atualizar_pipeline.py <id> "<campo>=<valor>" ["<campo2>=<valor2>"...]

Campos válidos (herdados + estado estruturado do Sales Decision Engine):
  empresa, dominio, setor, cidade, contato_principal, cargo, canal,
  status, data_prospeccao, dossie_path, observacoes, score_quente
  product, fit, intent, persona, authority, pain, pain_confirmed,
  pain_confidence, impact, impact_confidence, urgency, current_solution,
  technical_constraints, budget_signal, interest, objection_type,
  objection_detail, loss_reason, next_action, next_action_reason,
  last_interaction

NOTAS DE COMPATIBILIDADE
- O CSV antigo tinha 13 colunas. Este script escreve SEMPRE o schema
  completo (FULL_COLUMNS). Se o arquivo ainda tiver 13 colunas, a
  atualização preenche as novas com '' (equivalente a migrar na hora).
- `score_quente` permanece: é sinal de PRIORIDADE DE ABORDAGEM
  (topo de funil), NÃO o scoring comercial. FIT e INTENT (colunas
  dedicadas) são os eixos de decisão — ver references/opportunity-state.md.
- Faz backup automático em pipeline.csv.bak antes de escrever.
Ver referência: references/pipeline-csv-edicao.md (por que nunca usar join manual).
"""
import csv
import shutil
import sys
import os

PIPELINE = os.path.expanduser("~/prospeccao/pipeline.csv")

# Schema canônico e estável. Ordem importa: colunas originais primeiro,
# novas colunas de estado estruturado ao final (append-only → compatível).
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
CAMPOS = set(FULL_COLUMNS)


def fill(row):
    """Garante que um dict de linha contenha todas as colunas (default '')."""
    return {c: (row.get(c) or "") for c in FULL_COLUMNS}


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
    if not rows:
        print("❌ pipeline vazio")
        sys.exit(2)

    achou = False
    for i, r in enumerate(rows):
        if (r.get("id") or "").upper() == alvo:
            r = fill(r)
            for k, v in updates.items():
                r[k] = v
            rows[i] = r
            achou = True
            break
    if not achou:
        print(f"❌ empresa {alvo} não encontrada")
        sys.exit(2)

    # Sempre normaliza todas as linhas para o schema completo (migração inline).
    rows = [fill(r) for r in rows]

    shutil.copy(PIPELINE, PIPELINE + ".bak")
    with open(PIPELINE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FULL_COLUMNS, lineterminator="\r\n",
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
