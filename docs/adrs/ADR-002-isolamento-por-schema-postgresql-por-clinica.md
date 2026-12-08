# ADR-002: Isolamento por schema PostgreSQL por clínica

- **Status:** Superseded
- **Data:** 2019-04-02
- **superseded by:** [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)
- **relates to:** [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md)

## Contexto

O sistema guarda dados de saúde de pacientes, que a LGPD trata como dados sensíveis. Na reunião de kickoff, a CEO levou a orientação jurídica:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:55` — "ele recomendou que os dados de cada clínica fiquem isolados uns dos outros da forma mais forte que for viável, para que um erro de programação não exponha pacientes de uma clínica para outra."
- `docs/ARQUITETURA.md:28` — "O isolamento por schema existe por causa da LGPD."

- `contexto/atas/2019-04-02-kickoff-tecnico.md:62` — "Rafael observou que vai ser preciso um jeito de rodar as migrations em todos os schemas e de criar o schema quando uma clínica nova entrar."

## Opções consideradas

1. **Isolamento por um schema por clínica no banco** (escolhida):
   - `contexto/atas/2019-04-02-kickoff-tecnico.md:57` — "isolamento por **um schema por clínica** no banco."
2. **Banco único com a coluna `clinica_id` em cada tabela**, descartada:
   - `contexto/atas/2019-04-02-kickoff-tecnico.md:59` — "banco único com uma coluna `clinica_id` em cada tabela, filtrando por ela nas consultas."
   - `contexto/atas/2019-04-02-kickoff-tecnico.md:60` — "**Descartada** pelo risco de vazamento de dados entre clínicas: basta uma consulta sem o filtro para mostrar dados de outra clínica."

## Decisão

Cada clínica passa a ter um schema próprio, `clinica_<slug>`, com as mesmas tabelas; o schema `public` guarda só o que é comum. Na descrição de 2019:

- `docs/ARQUITETURA.md:32` — "o middleware `DefinirSchemaTenant` pega a clínica do usuário logado e troca o `search_path` da conexão para `clinica_<slug>, public`;"
- `docs/ARQUITETURA.md:33` — "as migrations das tabelas da clínica ficam em `database/migrations/tenant` e rodam em todos os schemas com `php artisan tenants:migrate`;"

O comando `tenants:criar` cria o registro, o schema e o usuário admin da clínica nova. A implementação está nos commits `3b304c1` (2019-05-06), `7a4da6a` (2019-05-08), `797ec44` (2019-05-10) e `47031f4` (2019-05-17). Em 2021, a autenticação do app do paciente levou esse modelo em conta, porque a tabela de tokens também ficava no schema da clínica ([ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md)).

## Consequências positivas

- `contexto/atas/2019-04-02-kickoff-tecnico.md:60` — "Com schemas separados, uma consulta esquecida não enxerga outra clínica."

## Consequências negativas

Registradas em 2022, depois do incidente de 12 de abril:

- `docs/postmortems/2022-04-12-deploy-travado.md:57` — "O tempo total é a soma do tempo de cada schema, e cresce com o número de clínicas."
- `docs/postmortems/2022-04-12-deploy-travado.md:11` — "O comando `php artisan tenants:migrate`, que aplica as migrations de `database/migrations/tenant` schema por schema, precisou passar por 380 schemas e levou cerca de 5h30 para terminar."
- `docs/postmortems/2022-04-12-deploy-travado.md:13` — "Durante esse intervalo, schemas já migrados e schemas ainda não migrados conviveram com o código novo no ar."

**Needs Input:** não há registro, de 2019, de avaliação do custo do modelo, como rodar cada migration em todos os schemas ou criar um schema por clínica.

## Evidências

- Commits: `3b304c1` (2019-05-06), `7a4da6a` (2019-05-08), `797ec44` (2019-05-10), `47031f4` (2019-05-17), `827b1b7` (2022-06-28, remoção do schema por clínica).
- Arquivos: `app/Http/Middleware/DefinirSchemaTenant.php`, `app/Console/Commands/TenantsMigrate.php`, `app/Tenancy/GerenciadorSchemas.php` (os três removidos em `827b1b7`), `app/Models/Tenant.php`.
- Rastros: `contexto/atas/2019-04-02-kickoff-tecnico.md` (linhas 55 a 62), `docs/ARQUITETURA.md` (linhas 23 a 37), `docs/postmortems/2022-04-12-deploy-travado.md` (linhas 11, 13 e 57).
