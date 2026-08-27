# Mensagem LinkedIn de PÁGINA DA EMPRESA (até 750 caracteres)

Além do convite de conexão (≤200 chars, sem nome/cargo — regra fixa do Jean),
o LinkedIn permite uma **mensagem mais longa na própria página da empresa** (ou no
perfil, via "Mensagem" aberta) de **até 750 caracteres**. Use esse formato para
empresas cujo dossiê tem contexto rico — é onde a pesquisa se paga.

## Quando usar

- Lead já mapeado (dossiê completo) e você quer uma abordagem com mais peso que o
  gancho de 10 minutos do convite.
- Preferencialmente na **página da empresa** (visão pública) ou DM aberta para o decisor.

## Estrutura (4 blocos)

1. **Abertura com prova de pesquisa** — citar dados do dossiê que mostram que você
   estudou a empresa de verdade: anos de mercado, associações (Aelo/SECOVI/CRECI),
   família no QSA, portfólio. Isso quebra o "cold pitch" e abre portas.
2. **Dor específica e comprovada** — citar a queixa real do Reclame Aqui / portal
   legado (ex.: "o portal Quéops não libera o boleto"), com o impacto de negócio
   (inadimplência por falha sistêmica, não por falta de cliente).
3. **Solução sem jargão técnico** — falar em benefício, NÃO em nomes de operação/
   SOAP/API (regra do Jean: e-mail/DM ao prospect não cita jargão; exceção: a URL
   do portal deles como prova de credibilidade, uma frase). "Conectamos o WhatsApp
   direto ao sistema que vocês já têm — sem trocar de plataforma."
4. **CTA concreto** — diagnóstico de 1 página / 5 minutos da equipe (não "10 minutos?"
   vago; algo que entrega valor).

## Regras de conteúdo (Jean)

- **NUNCA** nomes de operações do sistema (`InsereProspect`, `ListaUnidades`) nem
  jargão (`SOAP`, `web service`, `API`) — falar só em benefício.
- **SEMPRE** citar a URL do portal deles (ex.: `portal.scopel.com.br`) como prova de
  que você pesquisou — uma frase, sem detalhe técnico.
- Tom de Real Estate de alto nível quando o decisor está em grupo de elite (GRI/SECOVI).

## Exemplo trabalhado — Scopel (746 chars, validado 07/08)

```
Olá, Scopel. Acompanho 60 anos da empresa no mercado imobiliário — Aelo, SECOVI,
CRECI 004304-J, família Scopel (Eduardo, Ciro, Janete) à frente. Marca sólida, mas
no Reclame Aqui clientes relatam todo mês o mesmo: o portal do cliente (Quéops) não
libera o boleto, gerando atraso na cobrança e inadimplência por falha sistêmica.

A boa notícia: não exige trocar o Quéops. Conectamos a Solanis no WhatsApp da
empresa — cliente pede boleto, consulta parcela e acompanha status do lote na
conversa, com resposta na hora. Quem não recebe o boleto (e atrasa) passa a quitar
no dia. Tira a pressão do financeiro e resgata quem confia na marca há décadas.

Posso enviar diagnóstico de 1p (jornada de cobrança vs. fluxo via Solanis)? 5 minutos da equipe.
```

## Como validar o limite

Antes de salvar, contar caracteres (o LinkedIn corta sem aviso):

```python
len(mensagem.strip())  # deve ser <= 750; se passar, cortar o adjetivo redundante
```

Se passar de 750, cortar: reduzir a lista de sócios a "(Eduardo, Ciro, Janete)",
trocar "mercado imobiliário paulista" por "mercado imobiliário", ou encurtar o CTA.
