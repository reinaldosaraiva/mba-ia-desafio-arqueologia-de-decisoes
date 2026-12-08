# ADR-008: API REST versionada na URL

- **Status:** Accepted
- **Data:** 2021-02-17
- **relates to:** [ADR-001](ADR-001-monolito-laravel-com-telas-em-blade.md), [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md)

## Contexto

A Horalis passou a construir o app do paciente. O escopo da primeira versão e o lugar da API foram definidos no canal #arquitetura:

- `contexto/slack/arquitetura.md:80` — "primeira versão: ver horários livres, marcar, ver os agendamentos e cancelar"
- `contexto/slack/arquitetura.md:82` — "a api mora no mesmo monolito, em routes/api.php"

Ou seja, a API entrou no monólito de [ADR-001](ADR-001-monolito-laravel-com-telas-em-blade.md). O documento de arquitetura de 2019 previa outra coisa para o app:

- `docs/ARQUITETURA.md:69` — "App do paciente em React Native, consumindo uma API GraphQL."

## Opções consideradas

1. **REST com a versão na URL** (`/api/v1/...`), escolhida:
   - `contexto/slack/arquitetura.md:83` — "app de loja não dá pra forçar atualização, tem paciente que vai ficar meses com a versão velha instalada"
   - `contexto/slack/arquitetura.md:84` — "então a gente não pode quebrar contrato."
   - `contexto/slack/arquitetura.md:86` — "até seria, mas na URL é mais fácil de enxergar no log e de rotear."
2. **Versão no cabeçalho**, descartada:
   - `contexto/slack/arquitetura.md:85` — "versão no header não seria mais "correto""

**Needs Input:** nenhuma fonte registra uma comparação entre REST e GraphQL, embora o plano de 2019 previsse GraphQL.

## Decisão

API REST, com a versão no caminho da URL e dentro do mesmo monólito:

- `contexto/slack/arquitetura.md:84` — "se mudar muito, vira /api/v2 e a v1 continua viva até o pessoal atualizar"

- `contexto/slack/arquitetura.md:87` — "vai de URL. simples"
- `contexto/slack/arquitetura.md:93` — "fechado: REST, /api/v1, Sanctum com um token por dispositivo"

A implementação foi feita de `c1f87bc` (2021-03-09) a `b267361` (2021-03-17). A entrada em produção:

- `contexto/slack/arquitetura.md:100` — "/api/v1 em produção. app enviado pras lojas, esperando revisão da apple"

## Consequências positivas

O contrato da v1 se manteve até uma versão nova do app:

- `contexto/slack/arquitetura.md:157` — "o app 3.0 continua usando /api/v1, não precisou de v2"

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `c1f87bc` (2021-03-09), `5d1b376` (2021-03-11), `b267361` (2021-03-17), `4f09b9c` (2021-03-23, testes).
- Arquivos: `routes/api.php`, `app/Http/Controllers/Api/V1/HorarioController.php`, `app/Http/Resources/AgendamentoResource.php`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 80 a 87, 93, 100 e 157), `docs/ARQUITETURA.md` (linha 69).
