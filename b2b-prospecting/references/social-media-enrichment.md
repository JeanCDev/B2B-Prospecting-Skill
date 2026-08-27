# Enriquecimento por redes sociais — perfis oficiais de empresa e decisores

Camada de enriquecimento que complementa o fingerprint técnico e o mapeamento de CNPJ. O objetivo é localizar perfis sociais oficiais da empresa e perfis públicos dos decisores para entender porte, posicionamento, tom de comunicação, pessoas-chave e canais ativos de resposta.

**Quando usar:** em todo enriquecimento, depois da camada técnica e antes de montar o pitch.

## 1. Perfis oficiais da empresa

Buscar a empresa em todas as redes relevantes:

```text
web_search "<nome da empresa>" instagram OR "@<handle>"
web_search "<nome da empresa>" facebook
web_search "<nome da empresa>" linkedin company
web_search "<nome da empresa>" twitter OR X OR youtube OR tiktok
```

Registrar, quando existir:

- **Instagram:** handle oficial, atividade, volume aproximado de publicações, temas dos posts e sinais de atendimento ao cliente.
- **Facebook:** página oficial, informações públicas, avaliações e comentários que indiquem dores no atendimento.
- **LinkedIn da empresa:** porte aproximado, publicações recentes, vagas abertas e áreas que possam indicar oportunidades de automação.
- **X, YouTube e TikTok:** handle, atividade e relevância para o segmento.

### Pistas úteis

- Funcionários ou porta-vozes aparecem em vídeos e publicações.
- Agência ou parceiro responsável pelas redes pode ser uma ponte de contato.
- Hashtags de região, produto ou projeto ajudam a identificar público e parceiros.
- Ausência de rede ativa também é um dado de maturidade digital, mas não substitui o fingerprint técnico.

## 2. Perfis públicos dos decisores

1. Localizar sócios, administradores e responsáveis pelas áreas relevantes usando fontes de CNPJ.
2. Registrar nome completo e cargo somente quando confirmados.
3. Buscar cada pessoa em fontes públicas:

```text
web_search "<Nome Sobrenome>" linkedin OR instagram OR facebook <cidade>
```

Registrar apenas informações profissionais e públicas:

- **LinkedIn:** cargo atual, histórico profissional, empresas relacionadas, atividade e conexões em comum.
- **Instagram:** atividade pública, relação com a empresa e conteúdo profissional.
- **Facebook:** página ou perfil público, grupos profissionais e participação em eventos do setor.

### Verificação de grupo empresarial

Ao localizar um decisor, verificar em fontes públicas se ele participa de outras empresas. Registrar o grupo controlador no pipeline somente quando a relação estiver confirmada. Reavaliar o perfil do lead: grupos maiores podem ter orçamento maior, mas processo decisório mais lento.

## 3. Google Business Profile

Verificar e registrar o status da ficha pública da empresa:

```text
web_search "<nome da empresa> <cidade> avaliações OR estrelas OR Google"
web_search "<nome da empresa> <cidade> Google Maps"
```

Verificar:

- Ficha pública com endereço, categoria e avaliações.
- Link `maps.app.goo.gl` ou `g.page` confirmado.
- Fotos, horário, categoria e respostas às avaliações.
- Widget ou botão do Maps no site oficial.

Registrar no pipeline, com fonte:

```text
GBP: SIM ([nota]★, [N_AVALIAÇÕES]) — fonte: [FONTE]
GBP: NÃO CONFIRMADO — nenhuma ficha localizada na verificação
```

Se a ficha não existir ou estiver incompleta, registrar como oportunidade de criação ou otimização de presença local.

## 4. Canais ativos de resposta

- Verificar se a empresa responde comentários e mensagens no Instagram e Facebook.
- Conferir o WhatsApp e os formulários disponíveis no site oficial.
- Usar o LinkedIn como canal preferencial quando o decisor tiver perfil ativo.
- Registrar cada canal com URL e fonte confirmadas.

Exemplo genérico para `observacoes`:

```text
IG: [URL] ([atividade]) · FB: [URL] · LI empresa: [porte/atividade] · Decisor: [nome/cargo/perfil] · Grupo: [confirmado ou não localizado] · GBP: [status/fonte]
```

## 5. Checklist de saída

Por empresa, incluir no relatório:

- Instagram oficial e nível de atividade.
- Facebook oficial e sinais de dor no atendimento.
- LinkedIn da empresa e porte aproximado.
- Decisores com perfis públicos confirmados.
- Grupo controlador, quando confirmado.
- Google Business Profile: status, nota, avaliações e oportunidade de serviço.
- Fonte de cada informação registrada.

## 6. Cuidados

- Validar homônimos por cidade, cargo e empresa.
- Diferenciar perfil oficial da empresa de perfil pessoal ou de grupo relacionado.
- Tratar redes geridas por agência como evidência indireta.
- Não registrar dados pessoais não necessários para a abordagem.
- Não inferir cargo, grupo, telefone, e-mail ou problema a partir de sinais fracos.
- Buscar redes sociais não substitui o fingerprint técnico; as duas camadas são complementares.
