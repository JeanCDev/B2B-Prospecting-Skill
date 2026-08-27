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

## Melhor canal por perfil (matriz — exemplo)
| Empresa | Dono | Melhor canal confirmado |
|---|---|---|
| [Empresa A] | João Silva | LinkedIn ✅ + `financeiro@empresa-a.com.br` ✅ |
| [Empresa B] | Maria Santos | WhatsApp ✅ + LinkedIn ✅ |
| [Empresa C] | Carlos Oliveira | `contato@empresa-c.com.br` ✅ + `carlos@empresa-c.com.br` 🔶 |

## E-mails CONFIRMADOS por grupo (fonte: ReceitaWS + ConsultaSocio)
Processo padrão: buscar ReceitaWS → identifique padrão de domínio → valide com pelo menos 1 e-mail confirmado → inferir padrão para o dono.
- Grupos com múltiplas SPEs: padrão repetido em todas (ex.: contabilidade@, financeiro@).
- Empresas individuais: buscar contato geral + padrão nome.sobrenome@.
- **Validação:** sempre ter fonte confirmada antes de inferir para o dono.

## Telefones confirmados por empresa
Disponíveis em ReceitaWS (telefone comercial) + rodapé do site (WhatsApp, linhas diretas).
**Validação importante:** telefone comercial ≠ número pessoal do dono (usar como ponte até LinkedIn ou indicação).

## LinkedIn por dono
**Busca:** `"<nome> linkedin"` ou `site:linkedin.com/in "<nome dono>"`
**Validação:** confirmar cargo (sócio/diretor) e senioridade no perfil — ⚠️ ex.: perfil marcado como "Trainee" invalida como decisor.
**Se não localizar perfil pessoal:** usar `linkedin.com/company/<empresa>` para mapear liderança ou `linkedin.com/pub/dir/<Nome>/<Sobrenome>`.

## Banco de contatos (template)
Manter planilha com colunas por empresa:
- Nome / Cargo
- E-mail (CONFIRMADO/INFERIDO/NÃO LOCALIZADO)
- Telefone
- LinkedIn
- Fonte
- Canal de abordagem recomendado

**Atualizar a cada sessão nova de prospeccão.**
