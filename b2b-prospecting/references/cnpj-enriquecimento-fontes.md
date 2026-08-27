# Fontes de enriquecimento de CNPJ / decisores (validadas 05/08)

Ordem de uso recomendada para um dossiê de prospect:

## 1. ReceitaWS (API gratuita) — primeira chamada
- `curl -s "https://www.receitaws.com.br/v1/cnpj/<cnpj>"` — sem chave, sem bloqueio de datacenter.
- Retorna em UM JSON: `nome`, `fantasia`, `email` (fiscal, p.ex. `fiscal@empresa.com.br`), `telefone`, `logradouro`/`numero`/`bairro`, `municipio`/`uf`, `capital_social`, `qsa` (lista completa com `nome` e `cargo`).
- **Valor alto:** o `email` fiscal frequentemente revela o **domínio real do grupo** (não o do site) — dá a porta de entrada institucional e o padrão de e-mail. O QSA inclui **holdings PJ** — pista de grupo familiar.
- ⚠️ Rate limit real: HTTP 429 recorrente **mesmo espaçando ~2s**. Padrão robusto por CNPJ — retry com `sleep 20` (até 3 tentativas):
  ```python
  for attempt in range(3):
      try:
          req = urllib.request.Request('https://www.receitaws.com.br/v1/cnpj/'+cnpj,
                                       headers={'User-Agent':'Mozilla/5.0'})
          d = json.load(urllib.request.urlopen(req, timeout=30)); break
      except Exception as e:
          time.sleep(20)
  ```
- ⚠️ Terminal bloqueia `curl | python3` (pipe p/ interpretador) — flag "HIGH" mas auto-aprova. Alternativa limpa: baixar p/ arquivo e parsear depois.

## 2. cnpja.com — QSA detalhado
- URL: `https://cnpja.com/office/<cnpj>` — funciona via web_extract.
- Traz: sócios com **faixa etária**, holdings PJ com CNPJ do sócio, CNAEs, capital, e-mail e telefone (ex.: [Empresa] `contato@empresa.com.br`, (XX) XXXX-XXXX), endereço, regime tributário.
- Bom para detalhar a **família** (idades, quem é o fundador) quando ReceitaWS já deu os nomes.

## 3. cnpjcheck.com.br — S.A. com linha do tempo
- URL: `https://cnpjcheck.com.br/empresa/<cnpj>` — às vezes tem Cloudflare challenge (re-tentar), mas quando passa traz:
  - **Linha do tempo de entrada de sócios** (ex.: transição de gestão em YYYY/MM = janela de abordagem).
  - Contato da Receita (e-mail `contato@empresa.com.br`, telefone), CNAEs completos, capital.
- Melhor fonte quando a empresa é **S.A.** (capital alto, governança) — os diretores/presidente aparecem com cargo formal.

## 4. Outros (via web_search snippets — sem abrir a página)
- `srwatson.io/empresa/<cnpj>` — snippets mostram sócios e qualificação.
- `econodata.com.br/consulta-empresa/<cnpj>` — snippets com decisores.
- `advdinamico.com.br/socios/<nome>` — lista de empresas em que a pessoa é sócia (rede do grupo).
- `cnpj.biz/<cnpj>` — ⚠️ **bloqueado por VPN/proxy de datacenter** (retorna 422/block); útil só pelo snippet no web_search, não via web_extract.

## 4b. ConsultaSocio per-pessoa — maior rendimento para a teia do grupo (validado 05/08)
- URL: `https://www.consultasocio.com/q/sa/<nome-com-hifens>` — funciona via web_extract (sem bloqueio).
- ⚠️ **Paginado** (`?page=2..N`): os e-mails/telefones estão nas **fichas das empresas** que podem cair em páginas seguintes — page=1 às vezes só traz o cabeçalho + primeiras fichas. Varrer as páginas para pegar o padrão de e-mail do grupo.
- **Chave é buscar pela PESSOA (sócio/dono), não pelo CNPJ.** Retorna: nº total de empresas ativas do sócio, lista de sócios (outros membros da família/sócios PJ) e, para CADA empresa, endereço, telefone e **e-mail**.
- Dois usos de ouro:
  1. **Revelar o padrão de e-mail do grupo inteiro** — o e-mail de cada SPE repete o domínio (ex.: [Empresa] → `contato@empresa.com.br` em dezenas de SPEs; [Grupo] → padrão repetido). Um e-mail confirmado numa SPE vale para o grupo todo.
  2. **Mapear a holding/teia** — buscar por sócios e encontrar quantas empresas elas governam. Dá o porte real do dono e outras portas de entrada.
- ⚠️ Exemplos de nomes: `nome-sobrenome-completo`, `nome-composto` (também funciona com razão social).
- Preferir **nome completo do sócio** — nomes curtos comuns geram homônimos (validar pela empresa listada).

## 5. Lições desta rodada
- **Sempre validar a cidade/matriz pela Receita antes de confiar no pipeline.** O endereço de registro oficial pode diferir da localidade informada — corrigir os dados no dossiê.
- **QSA de família = abordagem familiar** — decidir pelo patriarca/geração atual conforme idade e cargo formal.
- **Grupo enorme** (múltiplas SPEs) → decisão demorada (governança), orçamento robusto; buscar o membro da **geração atual** como porta de entrada.
- RA (Reclame Aqui): para empresa com poucas avaliações o status é "sem reputação definida" — ainda assim as **reclamações individuais** são a dor concreta p/ o pitch.
