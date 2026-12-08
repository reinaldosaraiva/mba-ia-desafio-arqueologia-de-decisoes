# ADR-016: WhatsApp como canal principal, com SMS de fallback

- **Status:** Accepted
- **Data:** 2023-09-12
- **amends:** [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md)
- **relates to:** [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md), [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md)

## Contexto

[ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md) tinha posto o SMS como canal único de lembrete. Depois de um piloto em 40 clínicas, em julho e agosto de 2023, o WhatsApp passou a ser o canal principal. A justificativa registrada:

- `contexto/slack/geral.md:87` — "números do piloto (40 clínicas, julho e agosto): faltas caíram de 18% pra 11%"

## Opções consideradas

1. **Continuar só com o SMS**, descartada:
   - `contexto/slack/geral.md:93` — "por que não ficamos só no SMS, já que funcionava?"
   - `contexto/slack/geral.md:94` — "o SMS é o 18% do piloto. é caro por mensagem e paciente lê muito menos que whatsapp"
2. **WhatsApp como canal principal, com SMS de fallback** (escolhida).

## Decisão

WhatsApp como canal principal em todas as clínicas, só para pacientes que aceitaram, com SMS como alternativa quando não há aceite ou quando o envio falha:

- `contexto/slack/geral.md:85` — "a partir de hoje o WhatsApp é o canal principal dos lembretes em todas as clínicas. SMS fica de fallback"
- `contexto/slack/geral.md:86` — "o whatsapp só vai pra paciente com `aceita_whatsapp` marcado. sem aceite, ou se a mensagem falhar, sai SMS como antes"

A implementação reutilizou a interface de canais ([ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)) e o canal criado em [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md):

- `contexto/slack/geral.md:90` — "entrou como mais uma implementação do `CanalLembrete`, com uma cadeia que tenta o whatsapp e cai pro sms. quase não mexemos no job"

Os commits são `174d1ba` (2023-09-05), `e1dc55f` (2023-09-06, aceite no cadastro) e `16d93d2` (2023-09-12, canal principal com fallback). A decisão emenda a [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md): o SMS continua, mas deixa de ser o canal principal e único.

Desdobramento posterior, registrado só no histórico: em dezembro de 2023 o commit `5b4aca3` removeu a implementação do canal de e-mail, que tinha deixado de ser o canal padrão em [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md). Nenhuma fonte comenta essa remoção.

## Consequências positivas

- `contexto/slack/geral.md:87` — "faltas caíram de 18% pra 11%"
- `contexto/slack/geral.md:101` — "já teve 3 clínicas pedindo demo"

## Consequências negativas

- O aceite só podia ser marcado no painel:
  - `contexto/slack/geral.md:92` — "no app entra na próxima versão"

**Needs Input:** não há registro de medição depois da entrada em todas as clínicas; o único número é o do piloto.

## Evidências

- Commits: `174d1ba` (2023-09-05), `e1dc55f` (2023-09-06), `16d93d2` (2023-09-12), `0e38e8f` (2023-09-19, testes do fallback), `5b4aca3` (2023-12-05).
- Arquivos: `app/Lembretes/CanalComFallback.php`, `app/Lembretes/FabricaDeCanais.php`, `app/Models/Paciente.php`, `database/migrations/2023_09_06_104000_add_aceita_whatsapp_to_pacientes_table.php`, `app/Lembretes/Canais/EmailCanal.php` (removido em `5b4aca3`).
- Rastros: `contexto/slack/geral.md` (linhas 85 a 101).
