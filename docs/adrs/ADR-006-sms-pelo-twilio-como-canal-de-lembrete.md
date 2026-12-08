# ADR-006: SMS pelo Twilio como canal de lembrete

- **Status:** Accepted
- **Data:** 2020-03-10
- **amended by:** [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)
- **relates to:** [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)

## Contexto

Em março de 2020, a CEO relatou que os pacientes não liam os lembretes por e-mail e que as faltas tinham subido:

- `contexto/slack/arquitetura.md:46` — "paciente não lê e-mail"
- `contexto/slack/arquitetura.md:47` — "faltas subiram pra 22% em fevereiro"

As clínicas pediam SMS e, em muitos casos, WhatsApp:

- `contexto/slack/arquitetura.md:49` — "SMS. e muitas pedem WhatsApp, mas sei que isso é mais complicado"

## Opções consideradas

1. **Continuar só no e-mail, melhorando o texto e o horário**, descartada:
   - `contexto/slack/arquitetura.md:51` — "não dá pra continuar só no e-mail e melhorar o texto/horário? tipo mandar 24h antes e de novo 2h antes"
   - `contexto/slack/arquitetura.md:52` — "acho que não resolve. o paciente não abre o e-mail, não é questão de horário"
2. **SMS com provedor externo** (escolhida):
   - `contexto/slack/arquitetura.md:53` — "ficar só no e-mail não resolve as faltas. vamos de SMS"
   - `contexto/slack/arquitetura.md:54` — "provedor externo, não vou inventar nada. olhei o Twilio, API simples e tem número brasileiro"

## Decisão

Adotar o SMS como canal de lembrete, com o Twilio como provedor externo, em um canal único para todas as clínicas configurado no ambiente:

- `contexto/slack/arquitetura.md:59` — "por enquanto simples: um canal pra todo mundo, configurado no .env"

O SMS entrou como mais uma implementação da interface de canais ([ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)). O commit `ecca671` (2020-03-16) trocou o canal padrão de `email` para `sms`.

## Consequências positivas

Entrada em produção gradual, primeiro nas três clínicas parceiras:

- `contexto/slack/arquitetura.md:65` — "SMS em produção nas 3 parceiras primeiro."

**Needs Input:** não há registro de medição de faltas depois do SMS; o único número registrado é o do piloto de WhatsApp, em 2023.

## Consequências negativas

- Instabilidade do provedor, registrada em 2024:
  - `contexto/slack/arquitetura.md:162` — "o provedor de SMS ficou instável (Twilio estourando timeout direto) e vi job de lembrete preso e alguns repetidos"
- Custo e leitura, registrados em 2023, quando o WhatsApp passou a ser o canal principal ([ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)):
  - `contexto/slack/geral.md:94` — "é caro por mensagem e paciente lê muito menos que whatsapp"

## Evidências

- Commits: `850b301` (2020-03-10), `8aad430` (2020-03-12), `ecca671` (2020-03-16), `4c4d6a8` (2020-05-06, testes dos canais), `13eb367` (2020-09-09).
- Arquivos: `app/Lembretes/Canais/SmsTwilio.php`, `config/lembretes.php`, `app/Lembretes/Telefone.php`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 46 a 66 e 162 a 169), `contexto/slack/geral.md` (linha 94).
