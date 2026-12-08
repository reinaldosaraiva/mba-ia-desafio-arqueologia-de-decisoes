# ADR-007: Interface CanalLembrete para os canais de lembrete

- **Status:** Accepted
- **Data:** 2020-03-10
- **relates to:** [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md), [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md), [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md), [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)

## Contexto

Na mesma conversa em que o SMS foi escolhido ([ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md)), a CEO pediu que o WhatsApp ficasse preparado para o futuro. O job da fila de lembretes ([ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md)) era quem enviava.

- `contexto/slack/arquitetura.md:55` — "um dia vai ter WhatsApp, deixa preparado"

## Opções consideradas

**Needs Input:** nenhuma fonte registra alternativas consideradas para a forma de desacoplar o job dos provedores de lembrete.

## Decisão

O job não chama o provedor direto: ele usa uma interface de canal, e cada meio de envio vira uma implementação dela.

- `contexto/slack/arquitetura.md:56` — "o job não chama o Twilio direto. cria uma interface `CanalLembrete` com `enviar($paciente, $mensagem)`, e o e-mail vira só uma implementação dela"
- `contexto/slack/arquitetura.md:57` — "o SMS é outra implementação. quando vier whatsapp é só mais uma"

O commit `850b301` (2020-03-10) criou `app/Lembretes/CanalLembrete.php` e transformou o e-mail na primeira implementação. O commit `8e6ba6a` (2020-07-08) acrescentou uma implementação de log para desenvolvimento.

## Consequências positivas

Registradas em 2023, quando o WhatsApp entrou:

- `contexto/slack/geral.md:90` — "entrou como mais uma implementação do `CanalLembrete`, com uma cadeia que tenta o whatsapp e cai pro sms. quase não mexemos no job"
- `contexto/slack/geral.md:91` — "a interface de 2020 se pagou"

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `850b301` (2020-03-10), `8e6ba6a` (2020-07-08), `16d93d2` (2023-09-12).
- Arquivos: `app/Lembretes/CanalLembrete.php`, `app/Lembretes/FabricaDeCanais.php`, `app/Lembretes/Canais/EmailCanal.php` (removido em `5b4aca3`), `app/Jobs/EnviarLembreteAgendamento.php`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 55 a 57), `contexto/slack/geral.md` (linhas 90 e 91).
