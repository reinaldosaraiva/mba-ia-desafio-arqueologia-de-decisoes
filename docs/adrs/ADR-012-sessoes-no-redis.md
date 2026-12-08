# ADR-012: Sessões no Redis

- **Status:** Accepted
- **Data:** 2021-08-10
- **relates to:** [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md), [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md)

## Contexto

A sessão da equipe era a padrão do Laravel, guardada em arquivo:

- `docs/ARQUITETURA.md:59` — "A sessão é a padrão do Laravel, em arquivo"

Em agosto de 2021, com uma segunda instância da aplicação atrás do balanceador, os usuários passaram a ser deslogados:

- `contexto/slack/arquitetura.md:117` — "acho que explica outra reclamação de hoje: gente sendo deslogada do nada"
- `contexto/slack/arquitetura.md:118` — "sessão também tá em arquivo, storage/framework/sessions. trocou de instância, perdeu a sessão"

## Opções consideradas

**Needs Input:** nenhuma fonte registra que alternativas foram consideradas para o armazenamento da sessão.

## Decisão

Guardar as sessões no Redis já existente:

- `contexto/slack/arquitetura.md:122` — "e no mesmo movimento a sessão vai pro Redis, que a gente já tem no ElastiCache"
- `contexto/slack/arquitetura.md:126` — "sessão é só SESSION_DRIVER=redis, usa a conexão que já existe"

Foi decidida junto com o armazenamento dos anexos ([ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md)): as duas mensagens são de 2021-08-10. As mensagens foram escritas quando a segunda instância da aplicação, possível depois da migração para a AWS ([ADR-010](ADR-010-migracao-da-vps-para-a-aws.md)), entrou no ar. O commit `4e96d46` (2021-08-17) trocou os padrões de sessão e de cache para Redis.

**Needs Input:** nenhuma fonte registra uma decisão sobre o cache; o padrão de cache mudou para Redis no mesmo commit.

## Consequências positivas

- `contexto/slack/arquitetura.md:131` — "anexos copiados (uns 41 mil arquivos), sessão no redis, duas instâncias de volta no balanceador"

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `4e96d46` (2021-08-17).
- Arquivos: `config/session.php`, `config/cache.php`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 117 a 118, 122, 126 e 131), `docs/ARQUITETURA.md` (linha 59).
