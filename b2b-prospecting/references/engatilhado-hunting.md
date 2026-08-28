# Expansão de prospecção por setor — workflow "engatilhado"

Quando o Jean pede para **buscar mais empresas do mesmo ramo** ("vamos buscar mais empresas nesse ramo", "procure por empresas menores / menos tempo de mercado / landing ruim ou sistema legado sem WhatsApp", "deixe engatilhado pro enriquecimento depois"), NÃO é triagem de fila — é **caça proativa de novos candidatos** com verificação técnica rápida e registro no pipeline para enriquecimento futuro.

## Critérios de qualificação (o que o Jean pede)

Ordem de prioridade, por alvo:
1. **Empresa menor** (porte regional, não grupo nacional).
2. **Menos tempo de mercado** — usar o CNPJ como proxy rápido: **faixa do número** indica época de fundação (ex.: `32.xxx.xxx` ≈ ~2020, `10.xxx.xxx` ≈ ~2009, `01.xxx.xxx` ≈ anos 2000). Confirmar com cnpj.biz/econodata quando precisar de precisão.
3. **Landing ruim OU sistema legado sem integração com WhatsApp** — qualquer um dos dois já qualifica.

## Verificação técnica rápida (curl por candidato)

Para cada domínio candidato, UMA rodada de curl que responde tudo:

```bash
for d in <dominio1> <dominio2>; do
  echo "=== $d ==="
  curl -sL -m 15 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "https://$d/" -o /tmp/prospect_$d.html \
    -w "HTTP %{http_code} | %{size_download}B | %{url_effective}\n" 2>&1
  echo -n "  WP: "; grep -ociE "wp-content|wp-includes" /tmp/prospect_$d.html 2>/dev/null
  echo -n "  WhatsApp: "; grep -oiE "wa\.me/[0-9]+|api\.whatsapp" /tmp/prospect_$d.html 2>/dev/null | sort -u | head -2 | tr '\n' ' '
  echo
  echo -n "  Portal/Sistema: "; grep -oiE "portal-do-cliente|area-do-cliente|cliente\.|mega|sienge|fidelity|queops|expertsystem|uau|universal|vmulti|sistemadelta|login|2ª via|segunda via" /tmp/prospect_$d.html 2>/dev/null | sort -u | head -6 | tr '\n' ' '
  echo
done
```

Leitura do resultado:
- **Tamanho do download**: landing muito pequena (ex.: 5.7KB SPA) = presença digital fraca = bom alvo.
- **WP (wp-content)**: landing WordPress = caminho livre, mas se o portal é legado o pitch continua válido.
- **WhatsApp no site ≠ WhatsApp no portal**: o que desqualifica é o PORTAL ter integração, não o site. **Verificar SEMPRE o portal separadamente** (curl no link achado). Setpar tem wa.me no portal → prioridade menor; JVF/Cemara/Innovar/AVT não → TOP.
- **Achar o link do portal**: `grep -oiE 'href="[^"]*(portal-do-cliente|area-do-cliente|cliente|login|central)[^"]*"'` no HTML baixado → depois `curl` no URL do portal e grep por provedor/sistema.

## Fingeprint de portal → provedor (mapeados em `portal-providers-br.md`)

Achado valioso desta rodada (04/08/2026):
- **UAÚ** (`uauweb.uau.com.br/PortalUau_Site/...`) usado por **JVF e Le Mans** — 2 empresas no mesmo provedor legado.
- **Quéops** usado por **Constroi** (já no pipeline) E **Scopel** — mesmo sistema, **template de pitch já pronto é reutilizável**.
- Novo provedor = novo grupo de leads: ao achar UM cliente de um provedor legado, `web_search` por outros clientes do mesmo domínio de portal → várias empresas com o mesmo problema.

## Registro no pipeline

- Linha nova em `~/prospeccao/pipeline.csv` com **status `engatilhado`** (distinto de quente/aguardando/descartado).
- Campos preenchidos: CNPJ (se achado), portal (URL + provedor + stack), SEM/PORTA integração WhatsApp no portal, tempo de mercado, observação "ENGATILHADO p/ enriquecimento".
- Regra de ouro: verificação ao vivo (curl) antes de registrar — nunca registrar candidato só por snippet de busca.
- Prioridade no registro: provador legado SEM WhatsApp > empresa nova sem portal > landing fraca. Empresa que já tem WhatsApp no portal (ex.: Setpar) = registrar com "prioridade menor".
- **COLUNA `score_quente` (obrigatório)**: preencher em toda rodada de engatilhamento — ver `## Scoring de quentura` abaixo.

### Editar o pipeline.csv com segurança (mecânica do arquivo)

- O arquivo usa **CRLF** (`\r\n`) e há linhas com terminações idênticas → o tool `patch` falha com "Found 2/3 matches" em old_string repetido. **Editar via script Python** (`csv.reader` + `csv.writer(..., lineterminator="\r\n")`) reescrevendo o arquivo inteiro — nunca `patch` direto no CSV.
- **Match pelo ID (coluna 0), NÃO pelo nome fantasia (coluna 1)**: os IDs são as chaves canônicas MAIÚSCULAS (`Q3`, `JVF`, `LEMANS`, `CEMARA`, `SCOPEL`, `SETPAR`, `INNOVAR`, `AVT`) enquanto a coluna 1 tem o nome completo ("Q3 Empreendimentos"). Matching pelo nome só acerta por acidente quando ID == fantasia (caso SCOPEL/SETPAR) e **silenciosamente deixa os outros sem preencher** (pegou só 2/8 na 1ª tentativa).
- ⚠️ **PITFALL — NUNCA reescrever com `','.join` manual (corrompeu o arquivo em 05/08):** mesmo editando via Python, se a escrita for `'\r\n'.join(','.join(cell ...))` sem escaping/quoting, células que contêm VÍRGULA (sobretudo a coluna `observacoes`, que é cheia delas) perdem o quoting e o CSV quebra **silenciosamente** — linhas passam de 13 para ~25 colunas e nenhum erro é reportado. SEMPRE reescrever com `csv.writer(out, quoting=csv.QUOTE_MINIMAL, lineterminator='\r\n')` + `w.writerows(...)`.
- **Recuperação de CSV corrompido por esse bug (receita validada 05/08):** a quebra é previsível — colunas 0–10 intactas, `observacoes` (11) espalhada em várias colunas e `score_quente` no fim. Ler via `csv.reader`; para cada linha com `>13` colunas reconstruir como `row[:11] + [','.join(row[11:-1]), row[-1]]`; reescrever com `csv.writer(QUOTE_MINIMAL, CRLF)`; **validar** que toda linha voltou a ter exatamente 13 colunas (script Python contando `len(row)` por linha) antes de seguir — sem essa validação o arquivo segue corrompido sem aviso.
- Depois de preencher, validar com contagem no arquivo: `grep -c "padrão" ~/prospeccao/pipeline.csv` (esperado = nº de empresas).

## Scoring de quentura (OBRIGATÓRIO em toda busca "engatilhado")

Toda rodada de engatilhamento deve terminar com o **score 0–100** de cada candidata registrado na coluna `score_quente` do pipeline. Quanto MAIOR, mais quente (mais pronto pra enriquecer/abordar). Usar o script `~/prospeccao/scripts/score_leads.py` (editar o dict `EMPRESAS` com os valores verificados e rodar).

**Matriz de pesos (soma = 100):**

| Critério | Peso | Valores |
|---|---|---|
| `portal_automacao` — gargalo que o serviço resolve | 35 | legado_sem_wa=35 · sem_portal=30 · terceiro_sem_wa=28 · legado_com_wa=18 · moderno=8 |
| `landing_fraca` — presença digital fraca | 20 | minuscula(SPA<10KB)=20 · simples=15 · wp_basico=10 · wp_ok=5 |
| `novidade` — menos tempo de mercado (proxy CNPJ) | 20 | <10 anos=20 · 10–20=15 · 20–40=10 · 40+=5 |
| `porte` — empresa menor = decisão mais rápida | 15 | pequeno=15 · medio=10 · grande=5 |
| `canais` — canais de contato já identificados | 10 | completo(tel+WA+CNPJ)=10 · parcial=7 · pouco=4 |

**Faixas:** 80–100 MUITO QUENTE 🔥🔥🔥 (enriquecer + abordar primeiro) · 65–79 QUENTE 🔥🔥 · 50–64 MORNO 🔥 · <50 FRIO.

**Exemplo de preenchimento (valores de cada campo):** Q3 = `sem_portal(30) + wp_basico(10) + <10(20) + pequeno(15) + completo(10)` = **85 MUITO QUENTE**.

**Regras de atribuição:**
- `legado_sem_wa` = portal white-label de ERP legado (UAÚ, Quéops, Sistema Delta, Universal, Fidelity, VMulti...) **sem** `wa.me`/`api.whatsapp` no PORTAL. É o alvo perfeito.
- `sem_portal` = nenhum portal de cliente encontrado (pós-venda 100% manual) — empresa nova sem portal é greenfield.
- `terceiro_sem_wa` = portal de terceiro não-ERP (CvCRM, ExpertSystem) sem WhatsApp.
- `legado_com_wa` = legado MAS já tem WhatsApp no portal → desprioriza (ex.: Setpar 58).
- `novidade` por CNPJ: faixa `32.xxx.xxx`≈~2020, `10.xxx.xxx`≈~2009, `01.xxx.xxx`≈2000s. Confirmar cnpj.biz/econodata quando precisar.
- **Bônus implícito de abordagem** (não soma no score, mas anotar na observação): mesmo provedor de outra empresa já mapeada = reuso de template de pitch (ex.: Quéops Constroi+Scopel; UAÚ JVF+Le Mans).

## Saída para o Jean

- Relatório HTML (cards escuros, mesmo padrão visual dos templates de e-mail da skill) com 1 card por empresa, badge TOP para as melhores, enviado ao e-mail dele.
- **Tabela de score** com os pesos e a nota final por empresa (ordem decrescente), destacando os MUITO QUENTE.
- Resumo das lacunas: "JVF e Le Mans usam o MESMO portal UAÚ — um pitch serve pra duas", "Scopel usa Quéops — template da Constroi pronto".
- Encerrar perguntando qual TOP enriquecer primeiro (decisores + e-mails + pitch).

## Agendar o enriquecimento/campanha das engatilhadas (cron de trabalho)

Quando o Jean manda "amanhã às 10h vamos enriquecer X e Y e gerar toda a campanha", NÃO é
lembrete — é **cron de trabalho de agente** (padrão completo na skill `scheduled-reminders`,
seção "Agendar TRABALHO de agente"). Resumo do que usar:

- `schedule` em formato cron: "amanhã 10h BRT" = `0 13 DD MM *` (VPS em UTC, +3h).
- `skills=["b2b-prospecting"]` — o agente do cron já nasce com os playbooks (email-harvesting,
  social-media-enrichment, GMB, scoring).
- `enabled_toolsets=["web","terminal","file"]` — só o necessário.
- Prompt auto-suficiente com: pedido, dados do pipeline (CNPJ, portal, score, GMB), passos da
  skill a executar, caminhos de arquivo (pipeline.csv, dossiês, emails/), canal de entrega
  (e-mail do Jean + retorno à origem), e o que NÃO fazer ("não disparar — Jean aprova").
- Validado 04/08/2026: cron `5209feca43e9` (JVF + Le Mans, 05/08 10h BRT) enriqueceu e gerou
  a campanha sem disparar nada. Registrar `job_id` + escopo no resumo do dia.
- **PITFALL — cron de agente pode falhar com `HTTP 503` (LLM capacity busy) e deixar ZERO trabalho parcial** (caso real 05/08: o cron rodou às 10h BRT, `last_status: ERROR`, nenhum dossiê/e-mail criado; pipeline intacto). Quando o Jean pedir "pode executar agora", **rodar o enriquecimento manualmente na sessão** em vez de re-disparar o cron — é mais confiável e o trabalho é idêntico (mesmos passos da skill, sem dependência do provider LLM do cron).

## Pitfalls

- **Não confundir "empresa antiga" com "fora do alvo"**: Scopel tem 60 anos mas portal Quéops legado → continua valendo (o critério é o SISTEMA, não só a idade).
- **Falha de curl HTTPS em empresa pequena** → tentar `http://` antes de descartar (granviver só respondeu em http).
- **HTTP 406/block em alguns domínios** → refazer com User-Agent completo de Chrome + header Accept; se persistir, usar browser.
- **Número de telefone fixo ≠ WhatsApp**: só contar WhatsApp quando o grep achar `wa.me/<numero>` ou `api.whatsapp`, não quando achar telefone fixo.
- **"mega" no HTML do site pode ser só menção ao ERP interno** — confirmar o PROVEDOR do portal antes de classificar (ver pitfall do `*.megaerp.online` no catálogo).
