# Contato direto do dono — técnicas e banco por empresa (validado 05/08)

## Regras de inferência de e-mail do DONO
- **E-mail do dono é INFERIDO pelo padrão de domínio confirmado**, NUNCA confirmado sem fonte.
  Marcar `🔶 INFERIDO (validar)` vs `✅ CONFIRMADO (fonte)`. Ex.: `marcos@cemara.com.br`,
  `vinicius@innovar.emp.br`, `thomas.fae@avt.com.br` (padrão `nome.sobrenome@`), `jamil@setpar.com.br`.
- **Nunca usar e-mail inferido como destinatário ÚNICO de disparo** — usar como segundo
  destinatário/backup; o disparo principal vai sempre para e-mail confirmado.
- Uma fonte CONFIRMADA do padrão (ex.: `eduardo.lima@queirozdequeiroz.com.br` = funcionário do
  grupo) valida que o domínio existe e é usado — mas o formato do dono ainda é inferência
  (dono pode ter `nome@` vs funcionário `nome.sobrenome@`; ver pitfall corretor na SKILL).

## WhatsApp pessoal do dono NÃO está em base pública
- CNPJ/consulta-sócio só expõe o **telefone comercial da empresa** (Cemara/Innovar atendidos
  perto da diretoria, mas é o comercial). Esperado: não achar número pessoal do dono em
  ReceitaWS/ConsultaSocio/srwatson/econodata.
- Caminhos reais para o número pessoal: **LinkedIn** (conectar + pedir o WhatsApp) e **ponte de
  corretor/imobiliária** (padrão ABecker/Jaqueline — pedir indicação a quem já atende o dono).

## Melhor canal por perfil (matriz validada)
| Empresa | Dono | Melhor canal confirmado |
|---|---|---|
| Q3 (Frutal/MG) | Florencio/Raphael Queiroz | LinkedIn ✅ + `financeiro@queirozdequeiroz.com.br` ✅ (grupo) |
| Cemara (Americana/SP) | Marcos Dei Santi | WhatsApp (19) 3475-8000 ✅ + LinkedIn ✅ |
| Innovar (Marau/RS) | Vinicius Roso | `innovar@innovar.emp.br` ✅ + WhatsApp (54) 3342-9400 ✅ |
| AVT (Americana/SP) | Thomas Pereira Leite Fae | `contato@avt.com.br` ✅ + `thomas.fae@avt.com.br` 🔶 |
| Scopel (SP capital) | Eduardo Pereira Scopel | `contato@scopel.com.br` ✅ + LinkedIn 🔶 (validar se é o sócio) |
| Setpar (Rio Preto/SP) | Jamil Nassif / Bruna Tarraf | `societario@setpar.com.br` ✅ + LinkedIn ✅ |

## E-mails CONFIRMADOS por grupo (fonte: ReceitaWS + ConsultaSocio 05/08)
- **Grupo QDQ (Q3):** `financeiro@queirozdequeiroz.com.br`, `fiscal.gqq@queirozdequeiroz.com.br`,
  `eduardo.lima@queirozdequeiroz.com.br`, `fiscal@usinacerradao.com.br` (Cerradão).
- **Cemara:** `contabilidade@cemara.com.br` (repetido nas ~50 SPEs do grupo — padrão do grupo).
- **Innovar:** `innovar@innovar.emp.br`.
- **AVT:** `contato@avt.com.br`; padrão `nome.sobrenome@avt.com.br` (confirmado por corretor).
- **Scopel:** `contato@scopel.com.br`.
- **Setpar:** `societario@setpar.com.br`, `contabil@setpar.com.br`.

## Telefones confirmados por empresa
Q3 (34) 3421-1290/1200 · Cemara (19) 3475-8000 + WhatsApp 551934758000 · Innovar (54) 3342-5472
+ WhatsApp (54) 3342-9400 · AVT (19) 2109-7780/3400/3434/3444 · Scopel (11) 3089-4500 · Setpar
(17) 4009-7000/7007, (17) 3122-5000, 0800 878 7777.

## LinkedIn por dono (validado 05/08)
- Q3: Florencio `/in/florencio-queiroz-neto-06859789` ✅; Raphael `/in/raphael-queiroz-de-queiroz-3bb76015b` ✅.
- Cemara: Marcos `/in/marcos-dei-santi-47043b145` ✅; Raquel `/in/raquel-dei-santi-aab9b4295` ✅.
- Setpar: Jamil `/in/jamil-pedrozo-nassif-078b3b26` ✅; Bruna `/in/brunatarraf` ✅;
  Ricardo `/in/ricardo-tarraf-44ab83b1` ✅ (⚠️ perfil marca "Trainee" — validar senioridade).
- Scopel: Eduardo `/in/eduardo-scopel-70307312` 🔶 (advogado PUC "Scopel Empreendimentos" —
  validar se é o sócio diretor).
- Innovar (Vinicius Roso) / AVT (Thomas Fae, Edward Khebzou) / Setpar (Sérgio Tarraf):
  perfis pessoais NÃO localizados → usar `/company/<empresa>` ou `linkedin.com/pub/dir/<Nome>/<Sobrenome>`.

## Banco completo da sessão
`~/prospeccao/contatos/contatos_6_empresas.md` — planilha por empresa com tipo (CONFIRMADO/
INFERIDO/NÃO LOCALIZADO), valor e fonte. Atualizar ali a cada rodada nova.
