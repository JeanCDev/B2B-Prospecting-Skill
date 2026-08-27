#!/usr/bin/env python3
"""
validate_connection.py — Valida e gera mensagens de convite LinkedIn p/ prospecção B2B.

Regras fixas (Jean, 03/08/2026):
  1. Máximo 200 caracteres (limite real do convite LinkedIn na web).
  2. NÃO mencionar nome nem cargo do remetente (a pessoa vê no perfil).
  3. Foco na empresa-alvo + gancho curto ("10 minutos").

Modos de uso:
  Validar mensagens:    python3 validate_connection.py "Olá, [NOME]. Acompanho a [EMPRESA]..."
  Validar várias:       python3 validate_connection.py --multi "msg1" "msg2" "msg3"
  Ver exemplos:         python3 validate_connection.py --exemplos
  Gerar (placeholder):  python3 validate_connection.py --gerar "[NOME]" "[EMPRESA]"
                        (usa o template padrão, preenche placeholders e valida)
"""
import argparse, sys

MAX_CHARS = 200
BANNED = ["sou ", "meu nome", "meu nome é", "sou o", "sou a", "engenheiro", "desenvolvedor",
          "consultor", "freela", "senior", "software engineer", "jean"]

TEMPLATES = [
    "Olá, [NOME]. Acompanho o crescimento da [EMPRESA] e gostaria de trocar uma ideia sobre uma oportunidade de atendimento automático no WhatsApp — algo rápido, 10 minutos. Posso enviar o contexto?",
    "Olá, [NOME]. Vi o crescimento da [EMPRESA] e tenho uma ideia de atendimento automático no WhatsApp que pode destravar mais vendas. 10 minutos? Posso enviar o contexto.",
    "Olá, [NOME]. Acompanho a [EMPRESA] e acredito que a integração do WhatsApp ao sistema de vocês pode acelerar a captação de leads. Topa uma conversa rápida?",
    "Olá, [NOME]. Vi que a [EMPRESA] está crescendo e queria mostrar como o atendimento pelo WhatsApp pode ser automatizado e integrado ao sistema atual. 10 minutos bastam.",
    "Olá, [NOME]. Pesquisei a [EMPRESA] e identifiquei uma oportunidade de ganhar mais vendas no WhatsApp com o sistema que já usam. Seria possível uma conversa de 10 minutos?",
]

def validate(msg: str) -> tuple:
    """Retorna (ok, motivo, tamanho)."""
    n = len(msg)
    if n > MAX_CHARS:
        return False, f"excede {MAX_CHARS} chars ({n})", n
    low = msg.lower()
    for b in BANNED:
        if b in low:
            return False, f"menciona '{b}' (nome/cargo proibido)", n
    if n < 60:
        return False, f"muito curta ({n} chars) — sem contexto suficiente", n
    return True, "ok", n

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("msg", nargs="*", help="mensagem(s) para validar")
    ap.add_argument("--multi", nargs="+", help="validar várias mensagens")
    ap.add_argument("--exemplos", action="store_true", help="mostrar exemplos válidos")
    ap.add_argument("--gerar", nargs=2, metavar=("NOME", "EMPRESA"),
                    help="gerar mensagens do template preenchendo NOME/EMPRESA")
    a = ap.parse_args()

    msgs = []
    if a.gerar:
        nome, empresa = a.gerar
        for t in TEMPLATES:
            msgs.append(t.replace("[NOME]", nome).replace("[EMPRESA]", empresa))
    elif a.multi:
        msgs = a.multi
    elif a.msg:
        msgs = a.msg

    if a.exemplos:
        print(f"=== Exemplos válidos (máx {MAX_CHARS} chars) ===")
        for t in TEMPLATES:
            ok, motivo, n = validate(t)
            status = "✅" if ok else f"❌ {motivo}"
            print(f"\n{status} [{n} chars]\n{t}")
        return

    if not msgs:
        ap.print_help()
        sys.exit(1)

    all_ok = True
    for i, m in enumerate(msgs, 1):
        ok, motivo, n = validate(m)
        status = "✅ OK" if ok else f"❌ {motivo}"
        print(f"[{i}] {status} ({n}/{MAX_CHARS} chars)")
        print(f"    {m}\n")
        if not ok:
            all_ok = False
    sys.exit(0 if all_ok else 2)

if __name__ == "__main__":
    main()
