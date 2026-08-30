# Solanis (Orbit) — Dossiê do produto

**Orbit by Solanis** — plataforma de inteligência artificial / atendimento multiagentes.
Vários agentes em volta do mesmo atendimento, cada um com uma função, passando o bastão.

Fonte: https://solanis.ai (site oficial) e landing de proposta https://twogetherapp.cloud/crm/ (17/08/2026).

## O que é
SaaS de **atendimento multiagentes com IA**.
- **Posicionamento oficial:** "Inteligência artificial sob medida para devolver tempo às pessoas"
- **Diferencial:** "Libere seu tempo pra fazer o que só você pode fazer"
- **Formato:** plataforma que responde no WhatsApp, qualifica leads e organiza pós-venda
- **Integração:** conecta ao WhatsApp da empresa — respostas na hora, leads registrados automaticamente, sem trocar de sistema

## Dois formatos de trabalho

1. **IA sob demanda** — cliente traz o gargalo, Solanis devolve um sistema que roda sozinho e conversa com o que o cliente já usa. Escopo fechado, entrega por etapas. **Principal ângulo de prospecção.**
2. **Consultoria para empresas** — antes de construir, definir o que vale a pena construir. Bom para quebrar objeção de "não sei se preciso de IA".

## Recursos-chave
- Atendimento automatizado via WhatsApp (multiagentes, LangChain/LangGraph)
- Qualificação de leads em tempo real
- Integração com portais/ERPs existentes (não exige trocar de plataforma)
- Organização de pós-venda e SAC
- Histórico e visibilidade de interações

## Preço (valor real praticado)

- **Implementação Solanis: R$ 9.000** (escopo de implementação: mapeamento + desenho de fluxos + configuração de agentes IA + treinamento; usado nas propostas de 20/08 e 30/08/2026).
- **Mensalidade da plataforma: à parte, SEM valor fixo publicado** — conforme uso/quantidade de usuários contratados. Em proposta, mencionar a existência da mensalidade sem cravar número; plano ideal se define após discovery.
- ⚠️ A fórmula da skill `budget-proposal` (peso × taxa × horas) serve para o trabalho genérico; quando o serviço for implementação Solanis, usar o valor cheio de R$ 9.000 como referência de implementação.

## Prova social (clientes reais)
Positivo, ExperienceAI, Pichau, RH Brasil, MultiPedidos, Leilões do Brasil, Prosperium, Keys Investimentos, Pingo.
(Extraído de https://solanis.ai em 17/08/2026 — atualizar se houver novos clientes listados)

## Paleta e tipografia (identidade visual)

- **Fundo:** `#05080F` (preto azulado — tema escuro/galáxia)
- **Superfícies/cards:** `#0D1524`
- **Texto:** `#E9F1FB` (branco suave)
- **Acento:** `#5DB9F3` (azul celeste — "galáxia")
- **Fontes:** Instrument Serif (títulos), Instrument Sans (corpo), JetBrains Mono (detalhes)
- **Estilo:** minimalista, espacial, H1 serifada gigante

**Regra:** copiar ESSA paleta nas landing variants — não inventar cores próprias.

## Landing publicada

`https://twogetherapp.cloud/crm/` — validar links wa.me e status antes de qualquer campanha.
Estrutura: hero → problema (3 cards) → como funciona → benefícios → clientes → CTA → footer.
Tema: escuro (igual Solanis), CSS embutido, zero dependências, todos os CTAs apontam para número do Jean.

## Template de e-mail

- **Template HTML:** `templates/template-apresentacao-solanis.html`
- Usar para apresentações da Solanis por e-mail; preencher os placeholders da empresa,
  destinatário, gargalo, valor, CTA e prova social.
- O CTA já contém uma mensagem padrão pré-preenchida para o WhatsApp.

## Argumentos prontos de pitch

- "Libere seu tempo pra fazer o que só você pode fazer"
- "Inteligência artificial sob medida para devolver tempo às pessoas"
- "Responde no WhatsApp, registra lead sozinho, organiza o pós-venda — tudo sem trocar de plataforma"
- "Empresas como Positivo, Pichau e ExperienceAI já usam"

## ICP (clientes ideais por segmento)

| Segmento | Dor principal | Foco |
|----------|---------------|------|
| Imobiliária / Loteadora | Qualificação de lead no WhatsApp | Volume de prospect, atendimento 24/7 |
| Varejo / E-commerce | Atendimento e pós-venda escalável | Qualidade de atendimento, SAC |
| Contabilidade | Dúvidas de cliente no WhatsApp | Redução de ligações, centralização |
| Serviços gerais | Lead scoring + organização | Sem trocar de sistema atual |

## Diferencial de copy

**Anti-"finge entender de IA":** o mercado está cheio de promessas genéricas de inovação. O diferencial é posicionar a Solanis como **sob medida, não genérica** — resolver o gargalo ESPECÍFICO do cliente, não vender "IA para tudo".

## Combo com Organizee

Quando o prospect tem DOIS gargalos (interno + externo):
- **Organizee** = organiza a casa por dentro (documentos, contratos, processos)
- **Solanis** = responde o cliente por fora (WhatsApp, leads, SAC)

Ver `mensagem-apresentacao-produto.md` para templates prontos do combo.

## Links de referência

- Site oficial: https://solanis.ai
- Landing de proposta: https://twogetherapp.cloud/crm/
- Dossiê relacionado: `references/organizee-produto.md` (modelo de negócio similar)
