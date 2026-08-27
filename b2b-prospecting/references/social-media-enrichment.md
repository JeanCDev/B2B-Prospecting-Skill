# Enriquecimento por redes sociais — perfis oficiais de empresa E de pessoas

Camada de enriquecimento que COMPLEMENTA o fingerprint técnico (curl/portal) e o mapeamento de CNPJ. O objetivo é achar os **perfis sociais oficiais da empresa** (Instagram/Facebook/LinkedIn/X/TikTok/YouTube) e os **perfis pessoais dos decisores** (LinkedIn/Instagram/Facebook) para extrair o MÁXIMO de informação sobre quem decide e o que move a empresa.

**Quando usar:** em todo enriquecimento (empresas engatilhadas, quentes, aguardando). Depois da camada técnica (portal/stack) e antes de montar o pitch — os perfis sociais revelam: porte real, grupo controlador, posicionamento, tom, pessoas-chave, canais ativos de resposta.

## 1. Perfis oficiais da EMPRESA (buscar TODOS)

Padrão de busca (rodar para cada rede):
```
web_search "<nome da empresa>" instagram OR "@<handle>" 
web_search "<nome da empresa>" facebook
web_search "<nome da empresa>" linkedin company
web_search "<nome da empresa>" twitter OR "X" OR youtube OR tiktok
```

O que registrar por rede (se existir):
- **Instagram**: handle oficial, nº de posts/seguidores, o que postam (obras? corretores? pós-venda? — revela se a marca trata o cliente só na venda), reels com funcionários (encarregado de obras, corretores → nomes reais de gatekeepers).
- **Facebook**: página oficial, aba "Sobre" (endereço, CNPJ, ano de fundação às vezes), avaliações/comentários de clientes (SINAIS DE DOR!).
- **LinkedIn (company)**: nº de funcionários (porte real), últimos posts, quem curte/segue, vagas abertas (revelam sistemas/áreas carentes — ex.: vaga de "analista de CRM" = dor de automação).
- **X/Twitter, YouTube, TikTok**: se existirem, anotar handle; na maioria das loteadoras pequenas NÃO existem (ausência também é dado: pouca maturidade digital).

**Pistas que valem ouro no Instagram da empresa:**
- Reels com funcionários (nomes de corretores/encarregados → canais diretos).
- Menção de "agência parceira" que gerencia as redes (possível contato indireto).
- Hashtags de região/projeto (acham o público-alvo e parceiros).

## 2. Perfis pessoais dos DECISORES (a camada que mais rende)

Sequência:
1. Primeiro achar os decisores via CNPJ (ver `email-harvesting.md`/`viiv-case.md` — cnpj.biz/econodata/advdinamico listam o quadro). Registro o NOME COMPLETO + cargo.
2. Depois buscar o perfil pessoal de CADA nome:
```
web_search "\"<Nome Sobrenome>\" linkedin OR instagram OR facebook <cidade>"
```

O que extrair do perfil pessoal:
- **LinkedIn**: cargo atual confirmado, histórico (outras empresas do grupo → entender a holding), conexões em comum, formação (ESALQ/etc = nível do decisor), nº de seguidores/conexões (perfil ativo = responde melhor).
- **Instagram**: se é ativo, o que posta (vida pessoal × negócios), se segue a página da empresa, se tem postagens de projetos (decisor "de operação" vs "de bastidor").
- **Facebook**: público/perfil, grupos que participa (ex.: associações de loteadores, SECOVI), check-ins em eventos do setor (FENEG, ExpoLoteamento...).

**REGRA DO GRUPO (a descoberta mais valiosa):** ao achar o decisor, SEMPRE checar se ele é sócio/diretor de OUTRAS empresas (`advdinamico.com.br/socios/<nome>` → lista "Sócio de N empresas"). 
- Caso real (04/08/2026): Q3 Empreendimentos (Frutal/MG) parecia "empresa nova ~2020". O admin Florencio Queiroz Neto é sócio de **63 empresas** e Diretor Presidente do **Grupo Cerradão** (usina de cana/agronegócio); o sócio Raphael Queiroz de Queiroz (44 empresas) é do **Grupo Queiroz de Queiroz**. → A "empresa nova" é um **braço imobiliário de um grupo agro**. Isso muda o pitch: decisor é acostumado a investir, porte real é maior, e o "menos tempo de mercado" não se aplica à capacidade de pagamento.
- Sempre registrar a holding/grupo no pipeline e reavaliar o score (empresa de grupo → decisão pode ser mais lenta, mas budget maior).

## 3. Google Meu Negócio (GMB) — verificar SEMPRE e registrar status

**Passo obrigatório no enriquecimento** (Jean, 04/08/2026). Toda empresa do pipeline precisa ter o status GMB registrado. GMB é a **vitrine local de busca do Google** (a primeira coisa que o cliente vê ao digitar "<empresa> <cidade>") — sem ficha = perde cliente e credibilidade.

Como verificar (sem precisar de login):
- `web_search "<nome da empresa> <cidade> avaliações OR estrelas OR \"Google\""` → posts/menções com "X estrelas no Google" confirmam ficha ativa (ex.: Cemara postou "5,0 estrelas no Google"; corretor da JVF postou "nota máxima no Google").
- `web_search "<nome> <cidade> google maps"` → procurar link `maps.app.goo.gl` / `g.page` (ficha pública) vs apenas referência ao Maps.
- Buscar `<nome> <cidade> no Google Maps direto` e ver se há ficha com endereço completo + categoria + avaliações.
- Crossref com **44rev/outros agregadores** de ficha (mostram nota e nº de avaliações).
- Verificar se o **próprio site** embute widget do Google (`widgets.google.com`, botão "Como chegar" com `maps.app.goo.gl`) — indício de ficha ativa.

**Registrar no pipeline (coluna `observacoes`):** `GMB: SIM (5,0★, N avaliacões) — fonte: post IG oficial` ou `GMB: NAO CONFIRMADO (sem ficha localizada)`.

**REGRA DE NEGÓCIO (oferta de serviço):** se a empresa **NÃO possui** Google Meu Negócio ativo/completo → anotar no pipeline como **oportunidade de serviço** e **oferecer a criação/otimização do GMB** como serviço adicional junto do produto (mesmo funil, mais uma dor resolvida). GMB incompleto (sem fotos, sem categoria certa, sem avaliações respondidas) também é oportunidade de "otimização de ficha".

Status verificados em 04/08/2026 (empresas engatilhadas):
- **Cemara**: GMB SIM — "5,0 estrelas no Google" (postado no IG oficial) + `maps.app.goo.gl` no site.
- **JVF**: GMB SIM — "nota máxima no Google" (post de corretor parceiro) + ficha com endereço.
- **Q3**: GMB NÃO CONFIRMADO (não localizei ficha própria; site do grupo QDQ tem WhatsApp mas sem botão GMB) → **oportunidade de serviço**.
- **Le Mans (imobiliária)**: ficha presente (agregador 44rev) — o braço *urbanismo* a confirmar.
- **Scopel**: GMB NÃO CONFIRMADO na verificação (site sem botão GMB/widget) → verificar melhor; **oportunidade potencial**.
- **Setpar/Innovar/AVT**: GMB não confirmado de forma definitiva → revalidar no enriquecimento de cada uma.

## 4. Canais ativos de resposta (para abordagem)

- Verificar se a empresa RESPONDE no Instagram (posts de "fale conosco", DM ativo) e no WhatsApp do site.
- Comentários no Facebook/Reclame Aqui mostram o tempo de resposta real do pós-venda.
- Se o decisor tem LinkedIn ativo → canal preferencial (mensagem direta).
- Anotar TUDO no `pipeline.csv` (coluna `observacoes`) com fonte: `IG:@q3empreendimentos (ativo, 15 projetos) · FB:/Q3empreendimentosimobiliarios · LI company 65 seg · Grupos: Cerradão (Florencio Q. Neto, 63 emp, USINA AGRO) + Queiroz de Queiroz (Raphael Q. de Q., 44 emp)`.

## 5. Checklist de saída (adicionar ao relatório HTML do Jean)

Por empresa, no card:
- 🔗 Instagram oficial (handle + o que postam)
- 🔗 Facebook oficial (avaliações = dor?)
- 🔗 LinkedIn empresa (porte real)
- 👤 Decisores com perfil pessoal (nome + LinkedIn/IG + grupo/holding)
- 🏢 Grupo controlador (se achado)
- 🗺️ Google Meu Negócio (SIM/status + nota, ou **NÃO TEM → oportunidade de serviço**)

## 6. Pitfalls

- **Homônimos**: Raphael Queiroz/Fabiana Raphael Queiroz aparecem em buscas — conferir cidade/cargo/empresa antes de registrar.
- **Perfil da empresa vs perfil pessoal do mesmo nome**: distinguir (ex.: @grupoqueirozdequeiroz é da holding, não da Q3).
- **Instagram da empresa gerido por agência**: posts podem não refletir cultura interna — usar com cautela.
- **Não confundir porte**: empresa com "65 seguidores no LinkedIn" pode ser do mesmo grupo de uma usina com centenas de funcionários — o LinkedIn fraco da Q3 é do BRAÇO imobiliário, não do grupo todo.
- **Ausência de rede social também é dado** (empresa pequena/legada = menos maturidade digital = mais aberta a ajuda de tecnologia), mas não substitui a verificação de portal/stack.
- Buscar redes sociais NÃO substitui o fingerprint técnico — complementa (ver `engatilhado-hunting.md`).
