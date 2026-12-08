# ADR-004: Implantação numa VPS única

- **Status:** Superseded
- **Data:** 2019-04-02
- **superseded by:** [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md)

## Contexto

O MVP ia para o ar em julho de 2019 com três clínicas. A ata do kickoff registra a hospedagem:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:48` — "Hospedagem: uma VPS contratada pelo Rafael; ele cuida do servidor e dos backups."

## Opções consideradas

**Needs Input:** nenhuma fonte registra alternativas de hospedagem consideradas em 2019.

## Decisão

Rodar toda a produção numa única VPS:

- `docs/ARQUITETURA.md:63` — "Produção roda numa única VPS: nginx, PHP-FPM, PostgreSQL e o cron no mesmo servidor, com backup diário do banco feito pelo provedor."

O deploy era feito por script, criado no commit `48fa4b5` (2019-06-25):

- `docs/ARQUITETURA.md:65` — "O deploy é feito com `scripts/deploy.sh`."

**Needs Input:** nenhuma fonte diz por que se escolheu uma VPS única.

## Consequências positivas

- `docs/ARQUITETURA.md:63` — "com backup diário do banco feito pelo provedor."

**Needs Input:** não há registro de avaliação dessa escolha enquanto ela vigorou.

## Consequências negativas

Registradas em 2020, com mais clínicas em produção:

- `contexto/slack/arquitetura.md:25` — "isso pesaria no Postgres, que já fica apertado na VPS de tarde"
- `contexto/slack/arquitetura.md:68` — "o disco da VPS tá em 85%"

## Evidências

- Commits: `48fa4b5` (2019-06-25), `cad4e26` (2021-06-08, remoção do script de deploy).
- Arquivos: `scripts/deploy.sh`, `scripts/crontab` (os dois removidos em `cad4e26`).
- Rastros: `contexto/atas/2019-04-02-kickoff-tecnico.md` (linha 48), `docs/ARQUITETURA.md` (linhas 63 e 65), `contexto/slack/arquitetura.md` (linhas 25, 68 e 105).
