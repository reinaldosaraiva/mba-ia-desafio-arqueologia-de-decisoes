# ADR-009: Token opaco do Sanctum na API

- **Status:** Accepted
- **Data:** 2021-02-17
- **relates to:** [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md), [ADR-008](ADR-008-api-rest-versionada-na-url.md), [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)

## Contexto

Definida a forma da API ([ADR-008](ADR-008-api-rest-versionada-na-url.md)), faltava decidir como o app do paciente se autentica. A proposta inicial foi JWT com uma biblioteca de terceiros:

- `contexto/slack/arquitetura.md:88` — "pensei em JWT com tymon/jwt-auth, que eu usava no meu emprego anterior"

## Opções consideradas

1. **JWT stateless com a biblioteca tymon/jwt-auth**, descartado:
   - `contexto/slack/arquitetura.md:89` — "jwt stateless é chato de revogar."
   - `contexto/slack/arquitetura.md:89` — "paciente perde o celular, clínica bloqueia o paciente, como derruba o token?"
   - `contexto/slack/arquitetura.md:90` — "blacklist no cache, ou token curto com refresh"
2. **Token opaco do Sanctum, guardado no banco** (escolhido):
   - `contexto/slack/arquitetura.md:91` — "aí a gente reinventa sessão em cima de jwt. o Sanctum resolve: token opaco guardado no banco, revogar é apagar a linha"
   - `contexto/slack/arquitetura.md:92` — "e é oficial do laravel, menos uma dependência de terceiro. topo Sanctum"

## Decisão

Autenticar a API com um token opaco do Sanctum por dispositivo:

- `contexto/slack/arquitetura.md:93` — "fechado: REST, /api/v1, Sanctum com um token por dispositivo"

Como cada clínica tinha o próprio schema ([ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md)), a tabela de tokens ficou no schema da clínica e o app passou a identificar a clínica:

- `contexto/slack/arquitetura.md:94` — "a tabela personal_access_tokens fica em qual schema? o paciente loga antes de a gente saber a clínica"
- `contexto/slack/arquitetura.md:95` — "o app manda o slug da clínica no login e no header X-Clinica, e o middleware ajusta o search_path antes do sanctum"

A implementação está nos commits `4381c6b` (2021-03-02) e `e75f608` (2021-03-04).

## Consequências positivas

Benefícios apontados na discussão, e não uma avaliação posterior: revogar é apagar a linha do token no banco, uma dependência de terceiro a menos e um pacote oficial do framework (linhas 91 e 92 acima).

## Consequências negativas

- Identificar a clínica antes do login exigiu um ajuste no middleware do schema (linhas 94 e 95 acima).
- Depois da unificação do banco ([ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)), o commit `9356b12` (2022-07-12) mudou a identificação da clínica na API: passou a ser pelo dono do token.

**Needs Input:** nenhuma fonte registra uma avaliação dessa decisão depois de 2021.

## Evidências

- Commits: `4381c6b` (2021-03-02), `e75f608` (2021-03-04), `9356b12` (2022-07-12).
- Arquivos: `config/sanctum.php`, `app/Http/Controllers/Api/V1/AuthController.php`, `app/Http/Middleware/IdentificarTenantPorCabecalho.php` (removido em `9356b12`).
- Rastros: `contexto/slack/arquitetura.md` (linhas 88 a 95).
