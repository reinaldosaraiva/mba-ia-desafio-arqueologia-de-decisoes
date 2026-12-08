# ADR-003: Lembretes por e-mail em comando agendado síncrono

- **Status:** Superseded
- **Data:** 2019-04-02
- **superseded by:** [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md)

## Contexto

O lembrete por e-mail estava no escopo do MVP:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:25` — "lembrete do atendimento para o paciente por e-mail;"

Na mesma reunião, a ata já indicou a forma de enviar:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:50` — "Lembretes: comando agendado no cron (detalhes com a Juliana)."

## Opções consideradas

**Needs Input:** nenhuma fonte registra que alternativas foram consideradas em 2019 para o envio dos lembretes, por exemplo fila de mensagens ou envio no ato do agendamento.

## Decisão

Enviar os lembretes com o comando `lembretes:enviar`, agendado a cada 10 minutos, de forma síncrona pelo SMTP configurado, gravando o envio em `lembrete_enviado_em`. Implementado no commit `2187466` (2019-06-04) e descrito no documento de arquitetura:

- `docs/ARQUITETURA.md:49` — "Quem envia é o comando `php artisan lembretes:enviar`, agendado no `app/Console/Kernel.php` para rodar a cada 10 minutos; o cron do servidor chama o `schedule:run` a cada minuto."
- `docs/ARQUITETURA.md:51` — "envia o e-mail na hora (de forma síncrona, pelo SMTP configurado no `.env`) e grava `lembrete_enviado_em`."

O único registro de motivo é o da entrega, em 2019-06-03, um dia antes do commit `2187466` (2019-06-04):

- `contexto/slack/arquitetura.md:8` — "por enquanto síncrono mesmo, são 3 clínicas"

**Needs Input:** a ata não registra por que a opção escolhida foi um comando agendado.

## Consequências positivas

Atendeu enquanto o sistema tinha três clínicas:

- `contexto/slack/arquitetura.md:15` — "quando eu escrevi isso eram 3 clínicas e rodava em 20 segundos kkk"

## Consequências negativas

Registradas em fevereiro de 2020:

- `contexto/slack/arquitetura.md:13` — "o `lembretes:enviar` ontem às 18h levou 14 min pra rodar"
- `contexto/slack/arquitetura.md:14` — "como o cron chama a cada 10 min, a próxima execução começa antes da anterior acabar e as duas pegam os mesmos agendamentos"
- `contexto/slack/arquitetura.md:16` — "o envio é síncrono, uma conexão smtp por e-mail, e o smtp da VPS fica lento de tarde"

## Evidências

- Commits: `2187466` (2019-06-04), `136dc02` (2019-09-18, testes do comando), `d79772d` (2020-02-17, comando substituído pelo `lembretes:enfileirar`).
- Arquivos: `app/Console/Commands/EnviarLembretes.php` (removido em `d79772d`), `app/Console/Kernel.php`.
- Rastros: `contexto/atas/2019-04-02-kickoff-tecnico.md` (linhas 25 e 50), `docs/ARQUITETURA.md` (linhas 49 e 51), `contexto/slack/arquitetura.md` (linhas 8, 13 a 16).
