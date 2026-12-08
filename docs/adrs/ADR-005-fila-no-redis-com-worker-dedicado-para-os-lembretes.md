# ADR-005: Fila no Redis com worker dedicado para os lembretes

- **Status:** Accepted
- **Data:** 2020-02-12
- **supersedes:** [ADR-003](ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md)
- **relates to:** [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)

## Contexto

Em fevereiro de 2020, uma clínica parceira voltou a reclamar de lembretes duplicados. O diagnóstico foi registrado no canal #arquitetura:

- `contexto/slack/arquitetura.md:12` — "reclamando que paciente recebeu o lembrete duas vezes, às vezes três"
- `contexto/slack/arquitetura.md:13` — "o `lembretes:enviar` ontem às 18h levou 14 min pra rodar"
- `contexto/slack/arquitetura.md:14` — "como o cron chama a cada 10 min, a próxima execução começa antes da anterior acabar e as duas pegam os mesmos agendamentos"
- `contexto/slack/arquitetura.md:16` — "o envio é síncrono, uma conexão smtp por e-mail, e o smtp da VPS fica lento de tarde"

O envio síncrono de [ADR-003](ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md) tinha sido desenhado para três clínicas:

- `contexto/slack/arquitetura.md:15` — "quando eu escrevi isso eram 3 clínicas e rodava em 20 segundos kkk"

## Opções consideradas

1. **Fila no driver `database` do Laravel**, descartada:
   - `contexto/slack/arquitetura.md:24` — "database é o mais fácil, não precisa subir nada novo, só a tabela jobs"
   - `contexto/slack/arquitetura.md:25` — "database eu não queria. o worker fica fazendo polling e lock na tabela jobs o tempo todo, isso pesaria no Postgres, que já fica apertado na VPS de tarde"
   - `contexto/slack/arquitetura.md:26` — "e ainda tem a dúvida de em qual schema essa tabela ficaria"
2. **Amazon SQS**, descartada:
   - `contexto/slack/arquitetura.md:27` — "sqs seria legal mas a gente nem tá na aws"
   - `contexto/slack/arquitetura.md:28` — "não vou abrir conta na aws só pra ter fila. se um dia a gente for pra lá a gente revê"
3. **Redis com worker em contêiner separado** (escolhida):
   - `contexto/slack/arquitetura.md:29` — "então redis. sobe um container de redis na VPS e roda o worker num container separado"

## Decisão

Tirar o envio de dentro do comando agendado e despachar um job por lembrete, processado por um worker dedicado a partir do Redis:

- `contexto/slack/arquitetura.md:31` — "fechado: redis + worker dedicado. o comando vira `lembretes:enfileirar`, só seleciona o que tem que sair e despacha um job por lembrete"
- `contexto/slack/arquitetura.md:32` — "na fila `notificacoes`. separa da default pq vai ter outras coisas lá"
- `contexto/slack/arquitetura.md:34` — "precisa de uma trava pra não despachar o mesmo lembrete duas vezes se o worker atrasar"
- `contexto/slack/arquitetura.md:42` — "fila no ar. worker rodando no container `worker`, com supervisor reiniciando se cair"

O comando `lembretes:enviar` foi removido em `d79772d` (2020-02-17). O job `EnviarLembreteAgendamento` é o ponto onde os canais de envio se conectam ([ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)).

## Consequências positivas

- `contexto/slack/arquitetura.md:43` — "o enfileirar tá rodando em 3 segundos agora"
- `contexto/slack/arquitetura.md:44` — "nenhuma reclamação de duplicado desde ontem"
- `docs/postmortems/2022-04-12-deploy-travado.md:68` — "Os jobs de lembrete ficaram no Redis e puderam ser reprocessados."

## Consequências negativas

- No incidente de abril de 2022, os jobs da fila `notificacoes` falharam para as clínicas cujo schema ainda não tinha sido migrado:
  - `docs/postmortems/2022-04-12-deploy-travado.md:21` — "jobs da fila `notificacoes` falharam para clínicas não migradas."
- Em março de 2024, com o provedor de SMS instável, os limites de tempo do job e do worker fizeram lembretes se repetirem:
  - `contexto/slack/arquitetura.md:163` — "o job tava com timeout de 120s e 5 tentativas, e o worker com o timeout default de 60s. o worker matava o job antes, ele voltava pra fila, e às vezes o SMS já tinha saído"

  Os parâmetros foram ajustados no commit `83763e2` (2024-03-12).

## Evidências

- Commits: `e4cf1d5` (2020-02-12), `2fb26b9` (2020-02-13), `d79772d` (2020-02-17), `6252025` (2020-02-19), `8142e75` (2020-02-27), `83763e2` (2024-03-12).
- Arquivos: `docker-compose.yml`, `app/Jobs/EnviarLembreteAgendamento.php`, `app/Console/Commands/EnfileirarLembretes.php`, `config/queue.php`, `database/migrations/2019_08_19_000000_create_failed_jobs_table.php`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 12 a 44 e 162 a 169), `docs/postmortems/2022-04-12-deploy-travado.md` (linhas 21 e 68).
