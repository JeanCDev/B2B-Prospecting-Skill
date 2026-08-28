# Pitfalls — Aprendizados vira regras

Histórico de incidentes transformado em **regras simples** (o contexto de data/caso
serve apenas como documentação, não como instrução de execução).

## Regras de execução (derivadas de casos reais)

1. **Nunca dois agendadores independentes para a mesma campanha.** Centralize o
   agendamento de follow-ups num só lugar para evitar duplicidade. (caso Exto)
2. **Não cravar problema não verificado do prospect.** Se o dossiê não confirma
   a dor, vire oportunidade/benefício, não acuse o sistema atual. (caso Scopel)
3. **Confirmar se número é WhatsApp antes de gerar `wa.me`.** Telefone fixo não
   aceita WhatsApp — nesse caso o canal é e-mail/ligação. (caso AM Centro Contábil)
4. **LinkedIn é ação manual do Jean.** Nunca conectar automaticamente nem em nome
   dele. Entregue perfil + mensagem para ele copiar. (caso 03/08)
5. **Sempre entregar só o subconjunto pedido.** "Só as que faltaram" ≠ lote
   inteiro. Se não souber o estado, pergunte. (caso 14/08 over-delivery)
6. **Janela horária comercial.** Nada de lembrete de contato após ~18h BRT;
   revisão de manhã, lembretes espalhados 13h30–15h30 BRT. Cron em UTC (BRT−3).
7. **Não citar implantação (R$ 2.000 do Organizee) no primeiro toque nem no
   e-mail de apresentação.** Só em follow-up/proposta. (decisão 24/08)
8. **Pipeline espelha a realidade.** Após 1º toque → `contato`; após resposta →
   `engajado`; após proposta → `proposta_enviada`. Nunca deixar como `mapeado`
   após contato. (pitfall 27/08)
9. **Direção do `wa.me`:** no 1º toque/abordagem aponta para o **prospect**;
   só no e-mail de **proposta** aponta para o **Jean** (voz do prospect). Nunca
   inverter.
10. **E-mail de apresentação usa template canônico** (`email-organizee-
    apresentacao-template.html`), não HTML improvisado.
11. **Não alterar preço/produto da skill sem aprovação do Jean.** Monte
    proposta, espere OK, só então aplique.
12. **Bloco de código no Telegram:** meta (nome, cidade, links) FORA do bloco;
    texto puro DENTRO. Não entregue HTML à parte para copiar texto.
13. **Preview de e-mail:** usar `--preview-destino`, nunca `--preview` (inexiste).

## O que NÃO é mais regra

- "Primeiro toque deve ser a mensagem de redirecionamento para setor de compras
  verbatim." → **removido**. O primeiro contato é consultivo e personalizado
  (ver `references/outbound-first-contact.md`).

## Documentação de casos (para contexto, não execução)

- **Exto (04–05/08):** e-mails de corretores com padrão diferente do corporativo;
  separar CONFIRMADOS de INFERIDOS. Portal duplo (Multidados + Anapro).
- **Scopel (17/08):** acusar problema do portal sem confirmação afasta o prospect.
- **FS Contadores (24/08):** LinkedIn do dono achado via busca + domínio; registrar
  como canal adicional.
- **Viiv (03/08):** diretórios de CNPJ expõem quadro completo e às vezes e-mail de
  sócio; inferir padrão `nome.sobrenome@dominio`.
- **24/08:** mapear SPA pelo bundle JS; token de API curto (~2min) + refresh via
  cookie httpOnly.
