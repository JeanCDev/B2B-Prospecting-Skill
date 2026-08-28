# Multi-canal — Funções diferentes, não "tudo sempre"

> Não assuma `e-mail + WhatsApp + LinkedIn + Instagram = sempre`. Cada canal tem
> uma função. Escolha a sequência com base no **perfil do lead** e no estado da
> oportunidade. Não bombardeie o mesmo prospect em todos os canais sem sinal de
> interesse.

## Função de cada canal

| Canal | Função principal |
|-------|------------------|
| **WhatsApp** | Conversa. É onde a qualificação acontece (perguntas, descoberta). |
| **E-mail** | Contexto formal, materiais, proposta. Tem prova de pesquisa e CTA. |
| **LinkedIn** | Acesso ao decisor (dono/sócio). Alcance de quem não responde e-mail/WA. |
| **Instagram** | Contexto / legitimidade quando o lead está ativo lá. Uso leve. |

## Como escolher a sequência

- **Lead frio, decisor difícil de achar:** comece por LinkedIn (decisor) + e-mail
  (prova de pesquisa). WhatsApp só se houver número confirmado e for o canal dele.
- **Lead com WhatsApp confirmado e dor quente:** WhatsApp primeiro (conversa),
  e-mail como reforço/material.
- **Lead que não responde em um canal:** mudar de canal antes de repetir no mesmo.
- **Instagram:** só se o lead tem presença forte lá e o nicho for adequado.

## Princípio de não saturação

1. Respeite a cadência de `references/follow-up.md`.
2. Não abrir os 4 canais de uma vez sem sinal de interesse.
3. Intercale canais (não dois toques no mesmo canal no mesmo dia).
4. Janela horária comercial BRT: nada após ~18h; revisão de manhã, lembretes
   13h30–15h30 BRT. Cron em UTC (BRT−3).

## Avisos ao Jean (agendamento)

- Lembretes são crons `no_agent` que **imprimem** empresa + mensagem pronta +
  link (wa.me do prospect, ou perfil LinkedIn). `deliver=origin`.
- Para acessar **página da empresa**, o aviso deve trazer o link direto + a
  mensagem pronta (até 750 chars): prova de pesquisa + dor + solução + CTA.
- Conexões LinkedIn mantêm o padrão próprio (convite ≤200 chars, sem nome/cargo,
  validado por `scripts/validate_connection.py`).

## Verificação antes de disparar

- `wa.me` testado (abre com mensagem), apontando para o canal certo.
- LinkedIn ≤200 chars (`validate_connection.py`).
- Sintaxe dos `.sh` OK (`bash -n`).
- Nunca enviar e-mail de prospecção automaticamente: gerar → Jean revisa →
  dispara com `--from jean` sob demanda.
