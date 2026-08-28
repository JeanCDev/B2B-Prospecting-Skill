# Organizee — Dossiê do produto (dados reais do site oficial)

Fonte: extraído de https://organizee.vercel.app em 06/08/2026. Usar este dossiê para qualquer
campanha de prospecção/venda do Organizee — substitui estimativas anteriores.

**SaaS de gestão de documentos na nuvem** com **OCR** e busca inteligente por conteúdo.
- **Landing:** https://organizee.vercel.app · **App:** https://platform.organizee.cloud
- **Posicionamento:** *"Encontre qualquer documento em segundos"* (busca por conteúdo, não só nome de arquivo)
- **Recursos principais:** OCR · compartilhamento · segurança/auditoria · workflows de aprovação · LGPD-compliant
- **Formatos suportados:** PDF, DOC/DOCX, XLS/XLSX, PPT/PPTX, JPG/PNG/TIFF, TXT, e-mails
- **Contato:** WhatsApp (landing) · atendimento Seg–Sex 8h–18h, Sáb 9h–13h

## Prova social (clientes que aparecem no site)
- Logos: **Innovate Experience, WN, Nise, Entwick, MEC**
- Depoimentos com nome/cargo: **Leonardo Vieira** (Gerente Comercial, Innovate Experience) · **Lucas Nicolini** (Diretor Financeiro, I9Labs — "ROI alcançado em 3 meses") · **Lucas Mondini** (CTO, JL Software — documentação técnica).

## Planos e preços (modelo fechado em 24/08/2026)

Modelo de negócio = **implantação (setup único) + mensalidade recorrente**, igual à Solanis.
**Implantação fixa: R$ 2.000 para TODOS os planos** (valor único, independe do plano contratado).
**Sem fidelidade** (diferencial vs GEDs enterprise). Acima dos 3 planos → "Fale com a gente" (custom/projeto).

### Implantação (R$ 2.000 — incluso em todos os planos)
- Configuração do **tenant** (ambiente isolado da empresa).
- Provisionamento do **armazenamento** contratado.
- **Criação + consultoria** para o cliente aprender a usar e configurar os **workflows** (mapeamento dos processos + setup inicial).

### Mensalidade — 3 planos fixos (diferenciados por armazenamento · usuários · workflows)
| Plano | Armazenamento | Usuários | Workflows | Mensalidade |
|---|---|---|---|---|
| **Básico** | 15 GB | até 3 | 1 | **R$ 99/mês** |
| **Profissional** | 50 GB | até 10 | até 20 | **R$ 299/mês** |
| **Empresarial** | 250 GB | até 50 | ilimitados | **R$ 699/mês** |
| _Acima disso_ | custom | custom | custom | **Fale com a gente** |

### Exemplos de ticket (1º ano)
| Cliente | Implantação | Mensalidade | Total 1º ano |
|---|---|---|---|
| PCME (Básico) | R$ 2.000 | R$ 99 | R$ 3.188 |
| Escritório (Profissional) | R$ 2.000 | R$ 299 | R$ 5.588 |
| Empresa (Empresarial) | R$ 2.000 | R$ 699 | R$ 10.388 |

### Notas operacionais de preço
- **Desconto anual de 20%** continua aplicável (sobre a mensalidade).
- **Assistente de IA (RAG):** exige chave OpenAI do cliente (validado ao vivo: `POST /api/chat` sem chave → "Integração IA não configurada"). Posicionar como add-on ou item do plano Empresarial/"fale com a gente" — nunca "incluso grátis".
- **Migração de documentos legados** (papel/PDF espalhado): definir se entra nos R$ 2.000 ou é cobrada à parte por volume (decisão pendente de operação).
- Todos incluem suporte WhatsApp/e-mail.

### Modelo de e-mail de apresentação (reutilizável)
- **Template HTML:** `templates/email-organizee-apresentacao-template.html` (placeholders `[EMPRESA]` / `[NOME_DESTINATARIO]`).
- **Regra de conteúdo (decisão 24/08):** no e-mail de **apresentação** NÃO se cita a taxa de implantação (R$ 2.000). Menciona-se só a mensalidade a partir de R$ 99/mês + sem fidelidade como diferencial vs GEDs caros. A implantação é tratada numa conversa/seguimento posterior, não no primeiro contato.
- Ângulo do e-mail: (1) dor dos altos custos de GED tradicional (propostas opacas, implantação cara); (2) nosso valor inicial transparente (R$ 99/mês, sem fidelidade); (3) como funciona (OCR, busca, aprovações, auditoria/LGPD); (4) CTA WhatsApp (número do Jean, voz do prospect).

### Landing page (twogetherapp.cloud/organizee/)
- Publicada em `https://twogetherapp.cloud/organizee/` (pasta `/var/www/html/organizee/index.html`), no mesmo padrão da landing da Solanis (`/crm/`).
- Tema escuro igual à Solanis (fundo `#05080F`, acento `#5DB9F3`, fontes Instrument), standalone, CSS embutido, zero dependências.
- Estrutura: hero (badge + H1 + stats) → Problema (3 cards) → Como funciona (3 passos) → Benefícios (4 cards) → **Planos** (Básico R$99 / Profissional R$299 / Empresarial R$699, com destaque no Profissional) → CTA final verde → footer.
- **Regra de conteúdo (decisão 24/08):** a landing cita só a **mensalidade** (a partir de R$ 99/mês, sem fidelidade) como diferencial vs GEDs caros. A **taxa de implantação (R$ 2.000) NÃO aparece** na landing nem no e-mail de apresentação — só em conversa/seguimento.
- Todos os CTAs apontam pro **número do Jean** (`wa.me/5547984952690`) com texto na voz do prospect.

### Benchmarks de mercado (base da precificação — 24/08/2026)
- **Implantação de software de gestão (PME, SaaS):** R$ 1.000 a R$ 20.000 (fonte: Tedsys/ERP).
- **Solanis (referência interna):** R$ 9.000 de implantação.
- **GED/BPM sérios (Arquivei/Qive, Selbetti, Doc9):** não publicam tabela — modelo de proposta personalizada → o R$ 2.000 fixo do Organizee é diferencial de transparência.
- **Mensalidade concorrente revelada:** Arquivei R$ 39–249/mês (por nota fiscal, não por GB); Google Drive/Dropbox R$ 30–90/usuário.
- **Posicionamento de preço:** "a partir de R$ 99/mês + R$ 2.000 de implantação, sem fidelidade" vs sistemas caros de gestão documental (Arquivei, Doc9, Makro, Selbetti) que cobram por proposta e têm implantação opaca.

## ICP (clientes atuais já mostram o perfil)
Empresas de **tecnologia e serviços** (Innovate, I9Labs, JL Software, WN, Nise, Entwick, MEC).
Segmentos potenciais: escritórios de **contabilidade** (SPED/XML NF), **advocacia** (contratos/processos),
**clínicas** (prontuários + LGPD), **imobiliárias/loteadoras** (contratos/matrículas), PMEs em geral.
Perfil ideal: usa Drive/Dropbox "de qualquer jeito" OU ainda tem papel/pastas; 5–100 funcionários.
Posicionamento oficial do site: **"Pensado para PMEs e escritórios contábeis"** — a bagunça do dia a dia vira operação organizada, rastreável e automática.

## Posicionamento vs concorrentes (argumentos prontos)
- **vs Google Drive/Dropbox:** "Drive guarda; o Organizee **acha**" — busca por conteúdo (OCR), permissão e auditoria, LGPD-friendly.
- **vs sistemas caros (Arquivei, Doc9, Makro, Selbetti):** "a partir de R$ 99/mês (ou ~R$ 79/mês no plano anual com 20% de desconto), implantação em dias, sem fidelidade, ROI < 3 meses (caso I9Labs)".
- **vs papel/pastas:** busca em segundos, backup automático, acesso de qualquer lugar.
- Diferencial forte p/ advogados/contadores: **auditoria + relatórios** (conformidade).

## Stack técnica REAL (extraída do app em produção — 24/08/2026)

Fonte: inspeção do bundle JS da instância `https://organizee-v2.up.railway.app/` (HTML shell + `/assets/index-*.js`, públicos). Confirma e detalha a copy acima.

- **Frontend:** SPA React (Vite) — `index.html` shell + bundle em `/assets/`. Fontes: Fraunces + Inter Tight + JetBrains Mono.
- **Backend/API:** REST em `/api` (baseURL `"/api"`, `withCredentials:true` — cookies httpOnly). Stack Node/Go (não exposta no bundle).
- **Workflows visuais:** editor baseado em **React Flow** (`reactflow`) — nós arrastáveis, fluxo encadeado com condições/regras.
- **IA / LLM:** integra **OpenAI** (campo de API key em Settings → `/settings/ai`; link `platform.openai.com/api-keys`). Uso de **RAG** (381 ocorrências no bundle: retrieval sobre os documentos da empresa), **OCR** (Tesseract/serviço), embeddings/vetor para busca semântica.
- **Armazenamento:** **S3** (storage de arquivos/documentos), multi-tenant com isolamento por `tenant_id`.
- **Auth:** JWT (access + refresh via cookie httpOnly). Roles: **admin / owner / member / readonly** (4 papéis — confirma "administrador, gestor, operador, somente leitura" da copy).
- **Whitabel/tenants:** modelo multi-tenant (`tenant_id`, `tenant_name`) — cada empresa isolada.

### Endpoints da API (mapeados no bundle)
**Públicos/auth:**
- `POST /api/auth/register` (cria tenant + usuário)
- `POST /api/auth/login` (`withCredentials`, seta cookie)
- `POST /api/auth/refresh` (renova via cookie de refresh)
- `GET /api/health` → `{"status":"ok"}` (sem auth)

**Documentos:**
- `GET/POST /api/documents/` · `GET /api/documents/${id}/preview` · `GET /api/documents/${id}/download`
- `GET /api/documents/${id}/audit` · `GET /audit` (do tenant)
- OCR: campo `ocr_status` ∈ {pending, processing, completed, failed} (confirma leitura automática de PDF/imagem)

**Pastas:** `GET/POST /folders/`, `/folders/${id}`

**Formulários:** `GET/POST /forms`, `/forms/${id}` · `GET /api/public/forms/${id}` (link público, sem login) · `POST /api/public/forms/${id}/submit`
- Campos suportados: `text, email, number, phone, date, select, checkbox, textarea, file, cpf, cnpj, cep, currency` — **CNPJ e CEP com auto-preenchimento** (máscaras + consulta a base oficial, confirma a copy).

**Workflows:** `GET/POST /api/workflows/`, `/workflows/${id}` · `/workflows/executions/` · `POST /api/workflows/<id>/trigger` (gatilho manual)
- **Gatilhos (triggers):** `manual` (30), `schedule`/cron (29+6), `webhook` (18), `form_submit` (10), `document_upload` (8).
- **Nós/tipos:** `trigger/start`, `approval` (89 — aprovação humana), `condition` (15), `delay` (16), `notify` (18), `webhook` (18), `moveDocument` (3), `ocr` (3), `ai` (1).

**Aprovações:** `/approvals`, `/approvals/${id}` (fila de pendências + prazos).

**Assistente de IA (chat):** `POST /api/chat` (`{message, conversation_id?}`) · `GET /api/chat/conversations` · `DELETE /api/chat/conversations/${id}` — responde com base nos documentos do tenant (RAG).

**Usuários:** `/users`, `/users/groups`, `/users/invite`, `/users/me/complete-onboarding`.

**Auditoria:** `GET /api/audit/export` (exporta histórico imutável) · `/audit` (visão do tenant).

**Outros:** `/dashboard` (métricas), `/search` (busca textual + semântica), `/settings`, `/settings/ai`, `/profile`.

> Nota: a instância `organizee-v2.up.railway.app` está **no ar e responde** (vs. a nota de 06/08 de que `platform.organizee.cloud` estava fora). Revalidar domínio de produção/cadastro antes de campanha.

## Dados VERIFICADOS AO VIVO (tenant de teste — 24/08/2026)

Validação real batendo na API autenticada (`/api/health`→ok, token JWT admin). O tenant de exemplo ("Jean Teste") confirma o comportamento:

- **Usuário admin:** `jeangames15@gmail.com` (role `admin`, status `active`, MFA desligado) — mesmo e-mail do Jean.
- **Pastas:** pasta raiz "Docs" criada por padrão (isolada por `tenant_id`).
- **Formulário de exemplo:** "Formulário de contato" (público, `is_public:true`) com campos `email` (obrigatório) + `textarea`; **link público acessível SEM login** via `/api/public/forms/{token}` (confirmado: retorna o schema sem auth).
- **Workflow de exemplo:** "Aprovação" — trigger `form_submit` + ação `run_script` (executa JS), status `active`. Confirma o editor visual (React Flow) e o nó de script.
- **Auditoria:** registra `user_name`, `ip_address`, `resource_type`, `resource_name`, `action_type` (view/edit), `created_at` — histórico imutável com IP (conformidade).
- **Dashboard:** feed de atividade recente (últimas views/edits por usuário).
- **⚠️ Limite real do assistente IA:** `POST /api/chat` sem chave OpenAI retorna `{"error":"Integração IA não configurada. Configure a chave OpenAI em Configurações."}` → o chat RAG **só funciona após o cliente cadastrar a API key em `/settings/ai`**. Vender o assistente pressupõe que o cliente fornece a própria chave OpenAI (ou o Jean oferece isso como serviço de setup).

## ⚠️ Nota operacional (06/08/2026)
`platform.organizee.cloud` estava retornando a página placeholder do **Railway** ("The train has
not arrived at the station") — domínio não provisionado/apontando para o app. A landing
(`organizee.vercel.app`) está no ar, mas **cadastro/login/demo inacessíveis**. Resolver a
infraestrutura ANTES de qualquer campanha de captação (o site anuncia "Comece Agora" e "agende demo").
Revalidar no momento do uso — pode já ter sido corrigido.
