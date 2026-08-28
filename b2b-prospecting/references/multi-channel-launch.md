# Lançamento multi-canal: central de mensagens por pessoa × canal

Padrão validado no case Viiv (02/08/2026) quando o Jean pediu: *"personaliza a mensagem pra cada e-mail e canal, no formato de link pra abrir o canal específico + área pra copiar o texto, uma mensagem pra cada um em cada canal pra cobrir o máximo de terreno."*

> **Modelo de canal (v2, adaptativo):** não dispare os 4 canais em todo lead por
> padrão. Cada canal tem função (WhatsApp = conversa, e-mail = contexto/proposta,
> LinkedIn = acesso ao decisor, Instagram = legitimidade). Escolha a sequência pelo
> perfil do lead e pelo estado da oportunidade. Veja `references/multi-channel.md`.

## Quando usar
- Há **vários alvos** (CEO + funcionários) e **vários canais** (WhatsApp, e-mail, LinkedIn).
- O Jean quer disparar sozinho a partir de um único arquivo, abrindo cada canal com o texto já preenchido.
- Em vez de 15 mensagens soltas no chat, entregar **um HTML navegável** (funciona no celular) com card por pessoa.

## Estrutura do artefato (HTML)
1. **Cabeçalho:** título + data + remetente (ex.: "Jean Gomes (47) 98495-2690").
2. **Aviso destacado** (caixa amarela): e-mails "formato inferido" → testar 1 envio antes do disparo em massa; WhatsApp real só quando o número é público.
3. **Um card por pessoa**, com:
   - Nome + cargo.
   - Botão **WhatsApp** (verde #25D366): `https://wa.me/<numero>?text=<urllib.parse.quote(mensagem)>` — abre o zap com o texto pronto.
   - Botão **E-mail** (azul #1a5b8f): `mailto:<email>?subject=<quote(assunto)>&body=<quote(corpo)>` — abre o cliente de e-mail com assunto+corpo.
   - Botão **LinkedIn** (azul-escuro #0a66c2): link do perfil + **textarea com o texto do convite** (LinkedIn não aceita texto pré-preenchido via URL — sempre copiar/colar).
   - **Textarea cinza** (readonly, `onclick="this.select()"`) para copiar o texto manualmente quando o link não preenche.
4. Bônus: listar e-mail alternativo quando o formato inferido tem dúvida (ex.: `tulio.soubhia@` vs `tulio.soubhiaribeiro@`).

## Gerar com script Python (não à mão)
```python
import urllib.parse, html
wa = f"https://wa.me/{num}?text={urllib.parse.quote(msg)}"
mailto = f"mailto:{email}?subject={urllib.parse.quote(assunto)}&body={urllib.parse.quote(corpo)}"
```
- Salvar o gerador em `~/prospeccao/scripts/gerar_central_<empresa>.py` e o HTML em `~/prospeccao/emails/<empresa>-central-lancamento.html`.
- `html.escape()` em todo texto injetado nos textareas.

## Matriz de personalização por cargo (padrão que o Jean aprovou)
| Cargo | Ângulo da mensagem |
|---|---|
| **CEO / Presidente** | Oportunidade para a operação comercial; tom executivo; citar porte do grupo (ex.: "8 loteamentos, coligada ao Grupo Cerradinho") |
| **Finanças / Corporativo** | Eficiência, menos retrabalho manual, melhor aproveitamento do time de vendas |
| **Novos Negócios** | Inovação, jornada de compra moderna |
| **Marketing** | Leads do site/WhatsApp entram no ERP sem digitação; potencializa o tráfego que o marketing já gera (ROI) — a porta de entrada técnica |
| **Central de Vendas** | Mensagem "equipe", igual à proposta, com o canal WhatsApp real |

## Regras de conteúdo (corrigidas pelo Jean)
- **REMOVER todo detalhe técnico** do que vai ao prospect: nomes de operações do sistema (`InsereProspect`, `ListaUnidades`), jargão (`SOAP`, `web service`, `API`). Falar em benefício.
- **MANTÉM-SE a citação da URL do portal** (ex.: `vendasviiv.megaerp.online`) como prova de credibilidade — uma frase, sem detalhe técnico.

### ⚠️ VARIANTE AGGRESSIVA (case Exto, 04/08) — contradiz a regra acima quando o Jean pedir "agressivo"
Quando o Jean diz explicitamente *"mensagens devem ser agressivas com foco no pós-venda e nos e-mails o máximo de informações sobre o sistema deles pra mostrar que fomos a fundo"*, a regra de **remover detalhe técnico inverte**: LISTAR operações reais do sistema (ex.: `DadosCliente`, `GetClienteCpfCnpj`, `DadosOcorrencia`, `summary_of_payments_by_product`, `StatusFluxoMegaCRM`, `acordos_fechados_chatbot`), endpoints (WSDL SOAP + `?WSDL`, REST Swagger `/api/json/`), subdomínios descobertos e fatos do Reclame Aqui (nº reclamações, % resolvido, reputação, datas de reclamações recentes). O detalhe técnico vira a **prova de credibilidade** ("mostramos que fomos a fundo").
- Regra prática: seguir a última instrução explícita do Jean. Caso genérico/lançamento suave → remover detalhe. Pedido de "agressivo"/"mostrar que fomos a fundo" → maximizar detalhe técnico verificado.
- Tom agressivo ainda deve focar numa **dor concreta** (ex.: pós-venda manual com SLA 24h + reclamações) e fechar com CTA de baixo atrito (deep-link WhatsApp com mensagem pré-pronta).
- Número do `wa.me` no botão do e-mail/central = o do **vendedor** quando o prospect vai te chamar; na central de disparo ativo = o **número do alvo** (contexto diferente — ver `templates/outreach-messages.md` para a direção correta de cada caso).

## Cobertura esperada (exemplo Viiv)
- Central de Vendas: WhatsApp real.
- Tulio (CEO), João Paulo (Finanças), Bruno (Novos Negócios), Marcelo (Marketing): e-mail + LinkedIn.
- E-mails inferidos via padrão `nome.sobrenome@dominio.com.br`; validar sempre com fonte pública antes do uso.

### ⚠️ Correção do Jean (case Exto, 04/08): disparar para TODOS os e-mails confirmados
Quando o Jean pedir "disparo em massa pra todos os e-mails", **não** restringir aos 2 principais
(contato@/comercial@). Incluir **todos os e-mails CONFIRMADOS** do dossiê (ex.: atendimento@,
comercial@, curriculos@, douglas@, schimidt.telles@ — cada um com o tom adequado ao canal: SAC
recebe o eixo pós-venda, RH/comercial recebem o eixo comercial). Reação dele ao ver só 2 alvos:
*"Só vai enviar pra esses dois e-mails? E os internos dos caras? Vamos mandar pra todos."*
- Excluir do disparo canais claramente não-comerciais (ex.: canaldpo@/dpo@ = LGPD) — não faz
  sentido prospectar via canal de privacidade.
- Enviar para todos numa **janela de horários aleatórios** dentro do expediente BR (pedido do
  Jean: "horários aleatórios no horário comercial do Brasil"), com espaçamento mínimo entre
  5. **Lembretes de ação manual** (ex.: "conectar no LinkedIn com fulano", "mandar msg na central") podem ser agendados junto, em horários aleatórios, para o Jean executar a ação manual que não dá para automatizar (LinkedIn não aceita texto via URL).
     - ⚠️ **PITFALL (corrigido pelo Jean, case Exto 05/08): LinkedIn NUNCA é conexão automática.** Cron de LinkedIn = **lembrete que carrega o material pronto** (link do perfil + mensagem ≤200 chars), NÃO um job de agente com `enabled_toolsets=["web"]` que "conecta". Quando o Jean pedir "agenda o LinkedIn", o entregável é **perfis + mensagem pra ele copiar** — ele mesmo conecta. Na dúvida, perguntar/entregar o material em vez de agendar ação.

  ## Envio do artefato ao Jean
  - `send_email.py` agora suporta **anexo**: `--anexo caminho` (repetível). Ex.: `--from hermes --para jeangames15@gmail.com --assunto "..." --texto "..." --anexo ~/prospeccao/emails/viiv-central-lancamento.html`.
  - Regra de identidade: envios **para o Jean** (previews, arquivos de trabalho) usam `hermes@`; propostas/disparos **para prospect** usam `jean@`. Disparo em massa: o script `disparo_massa_exto.py` ganhou `--identidade jean` (default) e `--alvo <email>` (um e-mail por invocação, para agendar cada envio como job separado) — real send SEMPRE `--identidade jean`, preview (`--preview`) vai pra caixa do Jean.

## Agendamento de disparo coordenado (validado no case Viiv)
Quando o Jean pede para **agendar o envio em massa**, o fluxo é:
1. **Confirmar a DATA explicitamente** — o Jean uma vez corrigiu "é pra ser amanhã na verdade" (assumiu-se hoje). Sempre confirmar: "hoje ou amanhã?" antes de sortear horários.
2. **Sempre enviar os PREVIEWS antes** de agendar qualquer disparo real — o Jean aprova o conteúdo de cada destinatário primeiro (`--from hermes --para jeangames15@gmail.com --assunto "PREVIEW aprovação — ..."`), e só depois agendar.
3. **Horários aleatórios dentro da janela** — o Jean pediu "horário aleatório entre HH:MM e HH:MM horário de Brasília". Sortear (não fixar) os timestamps de cada envio dentro da janela. Atenção ao fuso: servidor roda em UTC, então converter o horário sorteado BRT→UTC (`TZ=America/Sao_Paulo date`).
4. **Remetente do envio real = `jean@`** (proposta), mesmo que o preview tenha saído como `hermes@`.
5. **Lembretes de ação manual** (ex.: "conectar no LinkedIn com fulano", "mandar msg na central") podem ser agendados junto, em horários aleatórios, para o Jean executar a ação manual que não dá para automatizar (LinkedIn não aceita texto via URL).

## Implementação prática com cronjob (validado no case Viiv, 03/08)

Quando o Jean diz "agendar tudo em horários sorteados aleatoriamente", a execução usa a tool `cronjob`. Padrão validado:

1. **Sortear horários com um script Python** (janela BRT, mínimo de espaçamento entre slots):
   ```python
   import random, datetime
   start = datetime.datetime(2026,8,3,8,33, tzinfo=datetime.timezone(datetime.timedelta(hours=-3)))
   end   = datetime.datetime(2026,8,3,15,21, tzinfo=datetime.timezone(datetime.timedelta(hours=-3)))
   slots = []
   while len(slots) < N:  # N = total de disparos
       t = start + datetime.timedelta(seconds=random.randint(0, int((end-start).total_seconds())))
       if all(abs((t-s).total_seconds()) >= 600 for s in slots):  # min 10 min entre eles
           slots.append(t)
   slots.sort()  # depois shuffle nos rótulos para intercalar e-mail/lembrete
   ```
2. **Dois tipos de job cronjob** — cada um com propósito claro:
   - **E-mail automático** → job com **agente** (sem `no_agent`), `enabled_toolsets=["terminal"]`, prompt = "envie executando o script ~/.hermes/scripts/<empresa>-email-<alvo>.sh; reporte o resultado". O agente roda o script e reporta confirmação/bounce.
   - **Lembrete pro Jean** → job **`no_agent=True`** + `script` que faz `cat <<'EOF' ... EOF` do texto pronto (link + mensagem + e-mail). Sem custo de LLM, entrega verbatim, `deliver` default (`origin`) cai no chat atual.
3. **⚠️ PITFALL — caminho do script é RELATIVO a `~/.hermes/scripts/`**: passar **só o nome do arquivo** (ex.: `viiv-lembrete-tulio.sh`), NÃO caminho absoluto. Caminho absoluto/home-relative → erro `Script path must be relative to ~/.hermes/scripts/`. (Falhou 5× no case Viiv até acertar.)
4. **Criar UM script .sh por alvo** (não um mega-script): `viiv-email-<alvo>.sh` (chama `send_email.py --from jean --para <email> --assunto ... --html ~/prospeccao/emails/<empresa>-email-<alvo>.html`) e `viiv-lembrete-<alvo>.sh` (cat do lembrete). Rodar `chmod +x` em todos.
5. **Schedule = ISO com offset BRT** funciona direto: `2026-08-03T08:39:23-03:00` (o scheduler converte; não precisa pré-converter pra UTC na hora de criar o job — mas exibir pro Jean em BRT).
6. **Confirmar com `cronjob action=list`** após criar tudo; cada job one-shot aparece com `schedule: once at ...` e `next_run_at` no fuso certo.

### Resultado esperado (Viiv, 9 jobs one-shot)
- 4 e-mails automáticos (jean@) + 5 lembretes pro Jean, todos em 03/08 entre 08:33–15:21 BRT, horários sorteados, intercalados (e-mail 08:39 → lembrete 09:54 → e-mail 10:26 → ...).

## ⚠️ PITFALL: crontab do SISTEMA duplica disparos do cronjob do Hermes (case Exto, 05/08)

Sintoma: o Jean reporta *"alguns e-mails mandados hoje deram ruim"* — e os logs dos crons do
Hermes mostram `✅ Enviado!`. A causa real pode ser um **agendador paralelo esquecido**:
um `crontab` do sistema Linux (fora do Hermes) rodando a MESMA campanha em horários
DIFERENTES, muitas vezes com um **script antigo e identidade errada**.

No caso Exto 05/08: os crons do Hermes disparavam `disparo_massa_exto.py --identidade jean`
às 08:15/09:30/10:15 BRT, enquanto um `crontab -l` do sistema ainda tinha 3 entradas
`disparo_exto_job.sh <1|2|3>` que usavam `send_email.py --from hermes` e rodavam às
12:00/13:21/15:24 BRT. Resultado: `atendimento@` e `comercial@` receberam **2 e-mails do mesmo
assunto** (o 2º com remetente errado), `douglas@` estava prestes a receber o duplicado.

### Como detectar (auditoria rápida quando o Jean disser "e-mails deram ruim")
1. `cronjob action=list` — ver os jobs do Hermes e o `last_status`.
2. **`crontab -l`** (usuário atual) + `sudo crontab -l` + `grep -r ... /etc/cron.d/ /etc/crontab /var/spool/cron/` + `systemctl list-timers` — procurar o MESMO script/empresa em outro agendador.
3. Verificar se o script paralelo usa `--from` diferente do canônico (`jean@` para prospect; `hermes@` só para previews do Jean). No log de disparo, o cabeçalho `📤 De:` expõe a identidade real de cada envio.

### Correção
- `crontab -l | grep -v '<script-antigo>' > /tmp/x && crontab /tmp/x` — remover as entradas duplicadas (mantendo comentários inofensivos).
- `chmod -x <script-antigo>` — desativar o script problemático para impedir execução manual acidental.
- Registrar auditoria no log da campanha (data/hora/ação) para rastreabilidade.
- Re-verificar: `crontab -l`, `/etc/cron.d`, systemd timers limpos; nenhum outro agendador referencia a campanha.

### Regra preventiva
- **Antes de agendar um disparo coordenado, auditar TODOS os agendadores** (Hermes cron + crontab do sistema + /etc/cron.d + systemd) e remover versões antigas do mesmo script. Uma campanha só deve ter UMA fonte de verdade de agendamento.
- **Identidade canônica**: disparo real de proposta = `--from jean`; preview/produto interno = `hermes@`. Se o log mostrar `--from hermes` para envio a prospect, é sinal de script legado.

## Disparo sequencial por prioridade (padrão validado 05/08 — 6 empresas em 1 janela)

Quando o Jean pede "agenda os e-mails de N empresas pra amanhã entre H1 e H2 BRT", o padrão
que rodou limpo nas 6 de 05/08 (Q3, Cemara, AVT, Innovar, Scopel, Setpar) é **sequencial**,
não aleatório — uma empresa por slot, espaçados e ordenados por score (maior primeiro):

1. **UM script `.sh` por empresa em `~/.hermes/scripts/disparo_<empresa>.sh`**:
   `send_email.py --from jean --para <dest> --assunto "..." --html ~/prospeccao/emails/email_<empresa>.html`. `chmod +x`.
2. **UM job `cronjob` one-shot por empresa**, `no_agent=True` + `script="disparo_<empresa>.sh"` (só o nome — caminho relativo a `~/.hermes/scripts/`), `enabled_toolsets=["terminal"]`, `deliver=origin`. **Real disparo de e-mail com `no_agent` + `.sh` funciona e custa 0 tokens de LLM** — o `.sh` chama `send_email.py` diretamente; não precisa de job com agente.
3. **Slots espaçados 1h** dentro da janela BRT pedida (ex.: 09:00, 10:00, 11:00, 12:00, 13:00, 14:00 BRT), prioridade por score.
4. **⚠️ FUSO — bare ISO = TZ do sistema (UTC nesta VPS):** a tool `cronjob` interpreta `2026-08-06T12:00:00` SEM offset como **UTC** (o `next_run_at` volta `+00:00`), e o sistema roda em UTC. Logo "9h–15h BRT" = agendar **12h–18h UTC** (BRT+3) OU passar offset explícito `-03:00`. Não agendar `09:00` achando que é BRT — o disparo sairia 6h da manhã no Brasil. Conferir `cronjob action=list` e ler o `next_run_at` em UTC antes de dar como certo.
5. **Preview `[TESTE]` → `jeangames15@gmail.com` (`--from jean`)** antes de criar os crons; o Jean aprova o corpo, só depois agenda.

## Material LinkedIn em markdown (`~/prospeccao/linkedin/material_conexao_<N>.md`)

Quando o Jean pede "avisos pra andar a solicitação no LinkedIn + mensagem de conexão" (e não a
central HTML com botões), o entregável validado é um **`.md` com um bloco por decisor**:
- **Perfil** com URL do LinkedIn (`linkedin.com/in/...`) — quando o perfil não é localizado com
  certeza (homônimos comuns: Roso, Fae, Tarraf), marcar `NÃO LOCALIZADO com certeza` + dar o
  `linkedin.com/pub/dir/<Nome>/<Sobrenome>` e a empresa (`/company/<empresa>`) como porta de
  entrada; **não inventar URL**.
- **Mensagem** ≤200 chars, sem nome/cargo, validada uma a uma com
  `scripts/validate_connection.py` (anotar `(NNN/200 ✅)`).
- **Aviso de validação** quando o snippet sugere senioridade diferente da esperada (ex.: perfil
  "Trainee" para um administrador) — flag para o Jean confirmar antes de conectar.
- **Ordem de envio sugerida** por prioridade + links de busca rápida para os perfis faltantes.

