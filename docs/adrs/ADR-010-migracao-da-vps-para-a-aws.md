# ADR-010: Migração da VPS para a AWS

- **Status:** Accepted
- **Data:** 2021-06-07
- **supersedes:** [ADR-004](ADR-004-implantacao-numa-vps-unica.md)
- **relates to:** [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md), [ADR-012](ADR-012-sessoes-no-redis.md)

## Contexto

Em junho de 2021, Thiago Fonseca entrou para cuidar da infraestrutura e anunciou no canal #arquitetura que a produção tinha deixado a VPS única de [ADR-004](ADR-004-implantacao-numa-vps-unica.md):

- `contexto/slack/arquitetura.md:103` — "o Thiago começou hoje e vai cuidar de infra"
- `contexto/slack/arquitetura.md:105` — "a migração da VPS pra AWS terminou na sexta. RDS, ElastiCache, aplicação e worker rodando lá. a VPS desliga dia 30"

## Opções consideradas

**Needs Input:** nenhuma fonte registra que alternativas foram consideradas.

## Decisão

Rodar a produção na AWS, com banco gerenciado (RDS), Redis gerenciado (ElastiCache), a aplicação e o worker. No repositório, o primeiro registro é o commit `69b2887` (2021-05-11), que preparou a aplicação para rodar atrás do balanceador; o commit `cad4e26` (2021-06-08) removeu o script de deploy da VPS. O resultado, descrito no postmortem de 2022:

- `docs/postmortems/2022-04-12-deploy-travado.md:27` — "Postgres gerenciado na AWS (RDS), uma instância"
- `docs/postmortems/2022-04-12-deploy-travado.md:28` — "Duas instâncias da aplicação Laravel atrás de um balanceador."
- `docs/postmortems/2022-04-12-deploy-travado.md:29` — "Um contêiner de worker para as filas."
- `docs/postmortems/2022-04-12-deploy-travado.md:30` — "Redis gerenciado (ElastiCache) para fila e sessões."

**Needs Input:** nenhuma fonte diz por que a produção migrou para a AWS, nem em que data a decisão foi tomada. A data desta ADR é a do anúncio da conclusão.

## Consequências positivas

**Needs Input:** nenhuma fonte avalia o resultado da migração. Há só o registro de uma característica do novo ambiente:

- `contexto/emails/2022-05-03-dpo-criptografia.md:20` — "o banco na AWS já está com criptografia de disco ativada"

## Consequências negativas

Com a aplicação em mais de uma instância, o estado guardado localmente deixou de servir, em agosto de 2021:

- `contexto/slack/arquitetura.md:116` — "upload caiu numa instância e o download na outra"
- `contexto/slack/arquitetura.md:118` — "trocou de instância, perdeu a sessão"

Esses dois problemas foram resolvidos por decisões próprias, [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md) e [ADR-012](ADR-012-sessoes-no-redis.md).

## Evidências

- Commits: `69b2887` (2021-05-11), `cad4e26` (2021-06-08).
- Arquivos: `app/Http/Middleware/TrustProxies.php`, `.env.example`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 103, 105, 116 e 118), `docs/postmortems/2022-04-12-deploy-travado.md` (linhas 27 a 30), `contexto/emails/2022-05-03-dpo-criptografia.md` (linha 20).
