# E-mail de prospecção HTML — estrutura padrão validada (05/08/2026)

Status: validado em 8+ empresas (Exto, JVF, Le Mans, Q3, Cemara, Innovar, AVT, Scopel, Setpar).
Modelos canônicos: `~/prospeccao/emails/email_*.html` — copiar o mais recente e adaptar (cor de header, copy, CTA).

## Estrutura (seguir na ordem)

1. **Header gradiente** (cor da marca — ex.: Q3 azul, Cemara verde, Innovar roxo, Scopel cinza, Setpar grafite) com:
   - label `Proposta Direta · Hermes`
   - título `[Empresa] — [gancho do prospect]`
   - subtítulo `WhatsApp ⇄ portal · sem trocar de plataforma` (variar: Setpar usa "Automação do que vocês já têm")
2. **Corpo em 3 blocos coloridos** (sempre nesta ordem):
   - `O que encontrei (dados reais)` — laranja `#fff7ed`/`#c2410c`: fatos verificados (Reclame Aqui, portal legado, botão WhatsApp fixo, sem GMB)
   - `O que vocês já têm (e a oportunidade)` — verde `#f0fdf4`/`#16a34a`: ativos reais (marca, porte, dados do portal prontos p/ automação)
   - `A proposta` — azul `#eff6ff`/`#1d4ed8`: o que a automação resolve, em linguagem de benefício (sem jargão)
3. **`O gancho:`** — 1 frase conectando a dor ao valor.
4. **CTA WhatsApp** (verde `#25D366`, rounded, `💬 Chamar no WhatsApp`) → `https://wa.me/5547984952690?text=<url-encoded>` com mensagem na **VOZ DO PROSPECT** citando a empresa.
5. **Legenda sob o botão:** "Interessados? Basta clicar e enviar a mensagem pronta — ela chega direto no meu WhatsApp."
6. **Assinatura** (bloco `#f9fafb`, borda top): Jean Gomes / Implementador Solanis · Integração de IA e WhatsApp para empresas / 📱 (47) 98495-2690 / ✉️ jean@twogetherapp.cloud / 🌐 link landing.
7. **FIM do e-mail = assinatura.** ⚠️ PROIBIDO rodapé "Enviado por Hermes · skill b2b-prospecting" nem data (correção do Jean 05/08) — em HTML direto E em scripts geradores (ex.: `gerar_mensagens_exto.py`).

## Ângulos de copy por perfil (aprendidos nas 6 de 05/08)

- **Sem portal / GMB fraco** (Q3): crescimento × atendimento digital; oferecer estruturação do GMB como bônus.
- **Marca boa no Google × RA ruim** (Cemara): "5,0★ no Google, e o Reclame Aqui?" — virar o jogo da reputação.
- **Gestão nova / porte** (Innovar): momentum de modernizar o pós-venda junto com a estratégia da nova presidência.
- **Dor financeira pública** (AVT, Scopel): distrato/cobrança mal comunicada; boleto que não libera → inadimplência que nasce de falha de sistema, não de vontade de pagar.
- **Já tem WhatsApp/app** (Setpar): NÃO oferecer "conectar o WhatsApp" (pareceria ignorância) — oferecer **automação/renegociação guiada** do que já existe; tom respeita a maturidade digital do prospect.

## Checklist pré-disparo

- [ ] `grep -c "Enviado por Hermes\|Gerado por Hermes\|skill b2b-prospecting" <arquivo>.html` = **0**
- [ ] `grep -c "</html>" <arquivo>.html` = **1**
- [ ] `grep -c "wa.me/5547984952690" <arquivo>.html` = **1** (CTA no número do Jean, nunca no do prospect)
- [ ] Assunto `[Empresa] — gancho real` (formato atual; o antigo `[MODERNIZAÇÃO] ...` caiu em desuso)
- [ ] Preview `[TESTE]` para `jeangames15@gmail.com` com `--from jean` ANTES de disparar (conferência do Jean)
- [ ] Disparo real: `python3 ~/.hermes/scripts/send_email.py --para <dest> --from jean --assunto "..." --html <arquivo>.html`
