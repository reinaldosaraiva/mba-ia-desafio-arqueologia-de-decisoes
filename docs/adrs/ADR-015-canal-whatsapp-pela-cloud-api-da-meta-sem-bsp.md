# ADR-015: Canal WhatsApp pela Cloud API da Meta, sem BSP

- **Status:** Accepted
- **Data:** 2023-09-05
- **relates to:** [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md), [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)

## Contexto

Desde 2020 as clínicas pediam WhatsApp e a resposta tinha sido deixar o terreno preparado:

- `contexto/slack/arquitetura.md:55` — "um dia vai ter WhatsApp, deixa preparado"

A preparação foi a interface de canais ([ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)). Em setembro de 2023 o canal de WhatsApp entrou, como mais uma implementação dessa interface, no commit `174d1ba` (2023-09-05).

## Opções consideradas

1. **Passar por um BSP (provedor de soluções de WhatsApp)**, descartada.
2. **Chamar a Cloud API da Meta diretamente** (escolhida).

A pergunta e a resposta foram registradas em 2023-09-12, no canal #geral:

- `contexto/slack/geral.md:95` — "por que direto na Cloud API da Meta e não num BSP?"
- `contexto/slack/geral.md:96` — "olhamos dois BSPs. cobram por mensagem em cima do que a meta já cobra, e seria mais um intermediário guardando dado de paciente"

## Decisão

Integrar o WhatsApp pela Cloud API da Meta diretamente, sem intermediário:

- `contexto/slack/geral.md:97` — "a Cloud API direta ficou simples: template aprovado no gerenciador da Meta e uma chamada HTTP por lembrete"

**Needs Input:** a data exata em que a decisão foi tomada não está registrada; a desta ADR é a do primeiro commit do canal. A justificativa acima foi registrada uma semana depois.

## Consequências positivas

- `contexto/slack/geral.md:97` — "uma chamada HTTP por lembrete"

**Needs Input:** não há registro de avaliação posterior dessa integração.

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `174d1ba` (2023-09-05).
- Arquivos: `app/Lembretes/Canais/WhatsAppCloud.php`, `config/lembretes.php`.
- Rastros: `contexto/slack/geral.md` (linhas 95 a 97), `contexto/slack/arquitetura.md` (linha 55).
