# Organizee — Proposta de Novo Modelo de Preços (PENDENTE DE APROVAÇÃO)

> ⚠️ **PROPOSTA, NÃO APLICADA.** O Jean refinou este modelo em 24/08/2026 mas NÃO aprovou a aplicação
> nos arquivos da skill ainda (regra: "não altere a skill/referências antes de eu revisar").
> A tabela de preços oficial em `organizee-produto.md` continua sendo a de 6 planos (R$ 79–1.299, por nº de arquivos)
> até o Jean aprovar e pedir a aplicação. Usar este arquivo só como rascunho de trabalho.

## Decisões já tomadas pelo Jean (24/08)
- **Só 3 planos fixos.** Acima disso → "Fale com a gente" (custom/projeto).
- **Armazenamento por GB**, NÃO por quantidade de arquivos.
- **Implantação (setup) fixa em R$ 2.000 para TODOS os planos** — inclui:
  - Configuração do **tenant** (ambiente isolado da empresa).
  - Provisionamento do **armazenamento** contratado.
  - **Criação + consultoria** para o cliente aprender a usar e configurar os **workflows**.
- Modelo igual à Solanis: **projeto (implantação) + mensalidade recorrente**.

## 3 planos fixos (especificações finais do Jean)
| Plano | Armazenamento | Usuários | Workflows | Mensalidade |
|---|---|---|---|---|
| **Básico** | 15 GB | até 3 | 1 | R$ 99/mês |
| **Profissional** | 50 GB | até 10 | até 20 | R$ 299/mês |
| **Empresarial** | 250 GB | até 50 | ilimitados | R$ 699/mês |
| _Acima disso_ | custom | custom | custom | **Fale com a gente** |

## Benchmarks de mercado que baseiam o modelo (levantados 24/08)
- Implantação de software de gestão (PME, SaaS): **R$ 1.000 a R$ 20.000** (fonte: Tedsys/ERP).
- Solanis (ref. interna): **R$ 9.000** de implantação.
- GED/BPM sérios (Arquivei/Qive, Selbetti, Doc9, Makro): **não publicam tabela** — proposta personalizada.
  → O R$ 2.000 fixo é diferencial de transparência.
- Mensalidade concorrente revelada: Arquivei R$ 39–249/mês (por nota fiscal, não GB); Drive/Dropbox R$ 30–90/usuário.
- Assistente IA (RAG) exige chave OpenAI do cliente → não pode ser "incluso grátis".

## Exemplos de ticket (1º ano)
| Cliente | Implantação | Mensalidade | Total 1º ano |
|---|---|---|---|
| PCME (Básico) | R$ 2.000 | R$ 99 | R$ 3.188 |
| Escritório (Profissional) | R$ 2.000 | R$ 299 | R$ 5.588 |
| Empresa (Empresarial) | R$ 2.000 | R$ 699 | R$ 10.388 |

## Pontos AINDA EM ABERTO (precisam de decisão antes de aplicar)
1. **Assistente IA (RAG):** incluso no Empresarial ou add-on à parte? (precisa chave OpenAI do cliente — verificado ao vivo: `POST /api/chat` sem chave → "Integração IA não configurada").
2. **Migração de documentos legados** (papel/PDF espalhado): entra nos R$ 2.000 ou é cobrada à parte por volume?
3. **Sem fidelidade** — manter como diferencial (copy atual do Organizee).
4. Landing atual vende por "nº de arquivos" → mudar pra GB exige atualizar o site (fora da skill).

## Checklist de aplicação (quando o Jean aprovar)
- [ ] Substituir tabela de 6 planos em `organizee-produto.md` por estes 3 + regra "fale com a gente".
- [ ] Adicionar seção "Implantação (R$ 2.000 fixo, o que inclui)" com os benchmarks.
- [ ] Atualizar "Posicionamento vs concorrentes" (mudar "a partir de R$ 79/mês" → "R$ 2.000 de implantação + R$ 99/mês").
- [ ] Resolver os 2 pontos em aberto (IA, migração) antes de publicar.
