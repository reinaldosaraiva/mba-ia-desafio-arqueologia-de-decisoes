# ADR-014: Schema único com tenant_id e escopo global

- **Status:** Accepted
- **Data:** 2022-05-20
- **supersedes:** [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md)
- **depends on:** [ADR-013](ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md)
- **relates to:** [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md)

## Contexto

Em 12 de abril de 2022, uma migration que criava uma coluna em todos os schemas de clínica levou 5h30, e as clínicas cujo schema ainda não tinha sido migrado ficaram com erro. O postmortem apontou o modelo de [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md) como causa:

- `docs/postmortems/2022-04-12-deploy-travado.md:57` — "O tempo total é a soma do tempo de cada schema, e cresce com o número de clínicas."
- `docs/postmortems/2022-04-12-deploy-travado.md:58` — "A pipeline troca o código primeiro e migra depois."

E abriu a ação que levou à reunião de 20 de maio:

- `docs/postmortems/2022-04-12-deploy-travado.md:80` — "Avaliar o modelo de multi-tenancy"

Na reunião, os dois problemas que qualquer opção precisava resolver:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:16` — "o tempo de migration cresce com o número de clínicas"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:17` — "durante o deploy existe um estado misto"

## Opções consideradas

1. **Manter um schema por clínica, rodando as migrations em paralelo**, descartada:
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:23` — "Manter um schema por clínica, rodando as migrations em paralelo por schema"
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:27` — "Só reduz o tempo; não muda a natureza do problema."
2. **Um banco por clínica**, descartada:
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:29` — "Um banco por clínica"
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:33` — "Piora o problema de migração"
3. **Schema único com Row Level Security (RLS) do Postgres**, descartada:
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:35` — "Schema único com Row Level Security (RLS) do Postgres"
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:41` — "conflita com o pool de conexões"
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:42` — "ninguém do time domina RLS."
   - `contexto/atas/2022-05-20-reuniao-tenancy.md:44` — "Rafael registrou que a ideia não é ruim em si e pode ser revisitada se o time ganhar experiência, mas não como base da mudança agora."
4. **Schema único com `tenant_id` e escopo global na aplicação** (escolhida).

## Decisão

Passar a ter um schema só, com a coluna `tenant_id` nas tabelas da clínica e o isolamento feito pela aplicação:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:50` — "todas as tabelas de clínica passam a ter `tenant_id`;"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:51` — "uma trait nos models (`BelongsToTenant`) aplica um escopo global que filtra por `tenant_id` e preenche o campo na criação;"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:52` — "um middleware identifica a clínica do usuário logado (ou do token, na API) e guarda o tenant atual para a requisição; os jobs carregam o `tenant_id` no payload;"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:53` — "o comando `tenants:migrate` deixa de existir; volta a ser `php artisan migrate` normal."

Motivo registrado:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:55` — "A migration passa a rodar uma vez só, independentemente do número de clínicas, e o deploy deixa de ter estado misto"

A unificação só começou depois da criptografia de campos estar em produção ([ADR-013](ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md)):

- `contexto/atas/2022-05-20-reuniao-tenancy.md:66` — "A unificação só começa depois que estiver em produção a criptografia de campos pedida pela DPO"

A implementação vai de `396964c` (2022-06-07) a `d7a7363` (2022-08-09). O schema por clínica foi removido em `827b1b7` (2022-06-28). A janela de migração em produção:

- `contexto/slack/arquitetura.md:147` — "janela de sábado concluída, contagens batendo em todas as tabelas"

### Divergência entre as fontes sobre o motivo

A ata registra que a economia de infraestrutura não foi o motivo:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:62` — "**Não foi motivo da escolha**; Rafael pediu para não vender a mudança internamente como economia, porque o motivo é o deploy."

Um ano e meio depois, no canal #geral, a unificação foi atribuída à economia:

- `contexto/slack/geral.md:103` — "a unificação do banco foi pra economizar no RDS"
- `contexto/slack/geral.md:104` — "sim, a conta caiu bastante depois disso"
- `contexto/slack/geral.md:105` — "perfeito, vou colocar no slide"

**Fonte adotada: a ata.** Por quê: (1) é contemporânea da decisão, redigida na reunião por Marcos Teixeira, e registra a frase de quem propôs a opção; (2) no Slack, a frase é uma pergunta induzida de quem não participou da reunião (os participantes estão em `contexto/atas/2022-05-20-reuniao-tenancy.md:7`), feita para um slide de conselho, e a resposta confirma que a conta caiu, não que a economia foi o motivo; (3) a nota que acompanha o material exportado avisa: `contexto/LEIA-ME.md:15` — "Mensagem de chat é escrita no calor do momento e nem sempre é precisa." A economia fica registrada como efeito colateral.

## Consequências positivas

- `contexto/atas/2022-05-20-reuniao-tenancy.md:55` — "A migration passa a rodar uma vez só, independentemente do número de clínicas"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:62` — "Efeito colateral bem-vindo, citado pelo Thiago": com um schema só, o número de conexões e o volume de metadados caem.

## Consequências negativas

Riscos discutidos na reunião:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:59` — "pode trazer dados de outra clínica" (consulta que fuja do escopo global)
- `contexto/atas/2022-05-20-reuniao-tenancy.md:60` — "a separação física deixa de existir"

Bug registrado depois, vindo da reescrita do comando de lembretes:

- `contexto/slack/geral.md:32` — "isso veio na reescrita do comando na unificação, em junho?"
- `contexto/slack/geral.md:33` — "veio."

Corrigido no commit `81c9949` (2022-11-08).

**Needs Input:** a ata previa um ensaio da migração em cópia do banco com tempo medido; nenhuma fonte registra o resultado do ensaio nem quanto durou a janela de produção.

## Evidências

- Commits: `396964c` (2022-06-07), `e75b0d0` (2022-06-08), `08fab1a` (2022-06-09), `f60eb60` (2022-06-14), `f61f605` (2022-06-21), `827b1b7` (2022-06-28), `9356b12` (2022-07-12), `d7a7363` (2022-08-09), `81c9949` (2022-11-08).
- Arquivos: `app/Tenancy/BelongsToTenant.php`, `app/Tenancy/TenantScope.php`, `app/Tenancy/TenantContext.php`, `app/Http/Middleware/IdentificarTenant.php`, `database/migrations/2022_06_09_162000_add_tenant_id_to_tabelas_da_clinica.php`, `app/Console/Commands/UnificarSchemas.php` (removido em `d7a7363`).
- Rastros: `contexto/atas/2022-05-20-reuniao-tenancy.md` (linhas 7, 16 a 17, 23 a 72), `contexto/emails/2022-05-03-dpo-criptografia.md` (linhas 14 e 25 a 26), `docs/postmortems/2022-04-12-deploy-travado.md` (linhas 57, 58 e 80), `contexto/slack/arquitetura.md` (linha 147), `contexto/slack/geral.md` (linhas 32, 33 e 103 a 105), `contexto/LEIA-ME.md` (linha 15).
