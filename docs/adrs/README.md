# Decisões de arquitetura da Horalis

Porta de entrada das decisões arquiteturais da Horalis, reconstruídas em 2026 a partir do código, do histórico do git e dos rastros que sobraram (atas, e-mail, Slack, documento de arquitetura de 2019 e um postmortem). O histórico prova o que mudou e quando. O porquê só entra quando alguma fonte o diz; onde nenhuma fonte responde, a ADR traz a marcação **Needs Input** dizendo o que falta saber. Como o trabalho foi conduzido está no [README da raiz](../../README.md).

## Como usar

- Vai mexer numa área? Leia primeiro a ADR dela. Uma ADR com status `Superseded` descreve uma decisão que já foi desfeita: não trate o que ela diz como vigente.
- ADRs com `Accepted` estão em vigor no código atual.
- Precisa de um motivo que está como Needs Input? Não complete com o que parece razoável: pergunte a quem estava lá.

## Lista das ADRs

| ADR | Título | Status | Data |
|---|---|---|---|
| [ADR-001](ADR-001-monolito-laravel-com-telas-em-blade.md) | Monolito Laravel com telas em Blade | Accepted | 2019-04-01 |
| [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md) | Isolamento por schema PostgreSQL por clínica | Superseded | 2019-04-02 |
| [ADR-003](ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md) | Lembretes por e-mail em comando agendado síncrono | Superseded | 2019-04-02 |
| [ADR-004](ADR-004-implantacao-numa-vps-unica.md) | Implantação numa VPS única | Superseded | 2019-04-02 |
| [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md) | Fila no Redis com worker dedicado para os lembretes | Accepted | 2020-02-12 |
| [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md) | SMS pelo Twilio como canal de lembrete | Accepted | 2020-03-10 |
| [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md) | Interface CanalLembrete para os canais de lembrete | Accepted | 2020-03-10 |
| [ADR-008](ADR-008-api-rest-versionada-na-url.md) | API REST versionada na URL | Accepted | 2021-02-17 |
| [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md) | Token opaco do Sanctum na API | Accepted | 2021-02-17 |
| [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md) | Migração da VPS para a AWS | Accepted | 2021-06-07 |
| [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md) | Anexos no S3 com URL temporária | Accepted | 2021-08-10 |
| [ADR-012](ADR-012-sessoes-no-redis.md) | Sessões no Redis | Accepted | 2021-08-10 |
| [ADR-013](ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md) | Criptografia de CPF e notas clínicas com hash de busca | Accepted | 2022-05-04 |
| [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md) | Schema único com tenant_id e escopo global | Accepted | 2022-05-20 |
| [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md) | Canal WhatsApp pela Cloud API da Meta, sem BSP | Accepted | 2023-09-05 |
| [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md) | WhatsApp como canal principal, com SMS de fallback | Accepted | 2023-09-12 |

## Linha do tempo

Em ordem de data da decisão. A última coluna diz o que aconteceu com a decisão depois.

| Data | ADR | Decisão | O que veio depois |
|---|---|---|---|
| 2019-04-01 | [ADR-001](ADR-001-monolito-laravel-com-telas-em-blade.md) | Monolito Laravel com telas em Blade | Em vigor |
| 2019-04-02 | [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md) | Isolamento por schema PostgreSQL por clínica | Substituída pela [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md) em 2022 |
| 2019-04-02 | [ADR-003](ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md) | Lembretes por e-mail em comando agendado síncrono | Substituída pela [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md) em 2020 |
| 2019-04-02 | [ADR-004](ADR-004-implantacao-numa-vps-unica.md) | Implantação numa VPS única | Substituída pela [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md) em 2021 |
| 2020-02-12 | [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md) | Fila no Redis com worker dedicado para os lembretes | Em vigor |
| 2020-03-10 | [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md) | SMS pelo Twilio como canal de lembrete | Emendada pela [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md) em 2023: o SMS virou fallback |
| 2020-03-10 | [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md) | Interface CanalLembrete para os canais de lembrete | Em vigor |
| 2021-02-17 | [ADR-008](ADR-008-api-rest-versionada-na-url.md) | API REST versionada na URL | Em vigor; o contrato da v1 seguiu até o app 3.0 |
| 2021-02-17 | [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md) | Token opaco do Sanctum na API | Em vigor; a identificação da clínica mudou em 2022 |
| 2021-06-07 | [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md) | Migração da VPS para a AWS | Em vigor |
| 2021-08-10 | [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md) | Anexos no S3 com URL temporária | Em vigor |
| 2021-08-10 | [ADR-012](ADR-012-sessoes-no-redis.md) | Sessões no Redis | Em vigor |
| 2022-05-04 | [ADR-013](ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md) | Criptografia de CPF e notas clínicas com hash de busca | Em vigor |
| 2022-05-20 | [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md) | Schema único com tenant_id e escopo global | Em vigor |
| 2023-09-05 | [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md) | Canal WhatsApp pela Cloud API da Meta, sem BSP | Em vigor |
| 2023-09-12 | [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md) | WhatsApp como canal principal, com SMS de fallback | Em vigor |

## Grafo de relações

Cada seta corresponde a uma relação declarada nos metadados de duas ADRs. `supersedes`, `amends` e `depends on` apontam da decisão mais nova para a mais antiga; `relates to` é uma relação sem direção. As caixas tracejadas estão com status `Superseded`.

```mermaid
flowchart LR
  subgraph a2019["2019"]
    ADR001["001 Monolito Laravel com Blade"]
    ADR002["002 Schema por clínica"]
    ADR003["003 Lembretes síncronos por e-mail"]
    ADR004["004 VPS única"]
  end
  subgraph a2020["2020"]
    ADR005["005 Fila no Redis com worker"]
    ADR006["006 SMS pelo Twilio"]
    ADR007["007 Interface CanalLembrete"]
  end
  subgraph a2021["2021"]
    ADR008["008 API REST versionada na URL"]
    ADR009["009 Token opaco do Sanctum"]
    ADR010["010 Migração para a AWS"]
    ADR011["011 Anexos no S3"]
    ADR012["012 Sessões no Redis"]
  end
  subgraph a2022["2022"]
    ADR013["013 Criptografia de campos"]
    ADR014["014 Schema único com tenant_id"]
  end
  subgraph a2023["2023"]
    ADR015["015 WhatsApp pela Cloud API"]
    ADR016["016 WhatsApp principal com fallback"]
  end
  ADR014 -->|supersedes| ADR002
  ADR005 -->|supersedes| ADR003
  ADR010 -->|supersedes| ADR004
  ADR016 -->|amends| ADR006
  ADR014 -->|depends on| ADR013
  ADR001 ---|relates to| ADR008
  ADR002 ---|relates to| ADR009
  ADR005 ---|relates to| ADR007
  ADR006 ---|relates to| ADR007
  ADR007 ---|relates to| ADR015
  ADR007 ---|relates to| ADR016
  ADR008 ---|relates to| ADR009
  ADR009 ---|relates to| ADR014
  ADR010 ---|relates to| ADR011
  ADR010 ---|relates to| ADR012
  ADR011 ---|relates to| ADR012
  ADR015 ---|relates to| ADR016
  classDef substituida stroke-dasharray: 5 5
  class ADR002,ADR003,ADR004 substituida
```

## Candidatos avaliados que não pediram ADR

O histórico e os rastros foram percorridos por inteiro: os 163 commits do repositório base foram classificados um a um. Muita coisa que mudou o sistema não é matéria de ADR. A regra usada é a do curso, a dos 3 Es: uma decisão pede ADR quando é **estrutural** (molda componentes, dados, integrações ou implantação), **evidente** (há registro de que foi uma decisão, e não só um commit ou um padrão do framework) e **estável** (vigorou por tempo relevante; experimento de semanas não conta). Faltando um E, fica fora.

### Decisões com evidência que ficaram fora

| Candidato | Evidência | Estrutural | Evidente | Estável | Por que não pediu ADR |
|---|---|---|---|---|---|
| Sessão da equipe em arquivo (2019) | `4cef92a`; `docs/ARQUITETURA.md:59` — "A sessão é a padrão do Laravel, em arquivo" | sim | não | sim | Era o padrão do framework, não uma decisão registrada. A decisão registrada é a troca, [ADR-012](ADR-012-sessoes-no-redis.md). |
| Anexos no disco local (2019) | `33e9bfb`; `docs/ARQUITETURA.md:55` — "Exames e documentos enviados pela recepção ficam no disco local do servidor" | sim | não | sim | Só descrição, sem registro de decisão; era o disco padrão do framework. A decisão registrada é a troca, [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md). |
| Sentry (2019) | `2bc64ae` | em parte | não | sim | Adoção de ferramenta em um commit, sem registro de decisão em nenhuma fonte. |
| Scheduler em contêiner próprio (2021) | `d93c79b` | em parte | não | sim | Só o compose de desenvolvimento muda; nenhuma fonte registra a decisão nem a produção. |
| Duas instâncias atrás do balanceador (2021) | `69b2887`; `contexto/slack/arquitetura.md:113` — "subi ontem no fim do dia a segunda instância da aplicação atrás do balanceador" | sim | não | sim | Relato de uma ação, sem registro de decisão nem de motivo. Fica como contexto das ADRs 011 e 012. |
| Evento de mudança de status do agendamento (2022) | `8aad4ed`, `9c5c3ab` | em parte | não | sim | Nenhuma fonte registra a decisão nem o motivo. |
| Busca com Laravel Scout e Meilisearch (2023) | `a08461f`, `0494bd3`, `8629f57`, revertidos em `a9de541`, `307e564`, `c99efbb`; `contexto/slack/geral.md:71` — "ok, mas é teste. duas semanas e a gente decide" | sim | sim | não | Teste de duas semanas, revertido; a arquitetura não mudou. Motivo registrado: `contexto/slack/geral.md:76` — "resultado do teste da busca: não compensou". |
| Remoção do canal de e-mail (2023) | `5b4aca3` | não | não | sim | O e-mail tinha deixado de ser o canal padrão em 2020, na [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md); o commit só remove código que já não era o canal padrão, e nenhuma fonte comenta a remoção. |
| Serviço de disponibilidade compartilhado (2025) | `e3b2252`, `8cd4f7d` | não | não | sim | Refactor sem registro de decisão; não muda componentes nem interfaces públicas. |
| Deploy pela pipeline | `cad4e26`; `docs/postmortems/2022-04-12-deploy-travado.md:32` — "O deploy é feito pela pipeline" | sim | não | sim | Não há registro de quando, nem de quem, nem de por quê. Está descrito no [HLD](../HLD.md) como mecanismo atual. |
| PostgreSQL como banco (2019) | `c5c258b`; `contexto/atas/2019-04-02-kickoff-tecnico.md:47` — "Banco: Postgres (o Rafael já deixou configurado)" | sim | não | sim | A ata só constata um fato anterior à reunião; não há registro de decisão. |

### Mudanças discutidas no Slack que não são decisão estrutural

| Mudança | Evidência | Estrutural | Evidente | Estável | Por que não pediu ADR |
|---|---|---|---|---|---|
| Troca do php-cs-fixer pelo Pint (2023) | `d179407`, `97ab0bf`; `contexto/slack/geral.md:50` — "vai ter um commit grande só de formatação, uns 120 arquivos" | não | sim | sim | Ferramenta de formatação: não muda a estrutura do sistema. |
| Timeout, tentativas e backoff dos jobs (2024) | `83763e2`; `contexto/slack/arquitetura.md:164` — "vou ajustar no `EnviarLembreteAgendamento`: `$timeout = 30`, `$tries = 3` e `$backoff` de 30, 120 e 300 segundos" | não | sim | sim | Ajuste de parâmetros da decisão da [ADR-005](ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md). |
| Upgrade para Laravel 10 e PHP 8.2 (2023) | `40d1dc9`, `9e96e89`; `contexto/slack/arquitetura.md:156` — "nada, só dependência. e o composer.lock vai passar a ser versionado" | não | sim | sim | Manutenção de dependência, sem mudança de arquitetura. |
| Entrypoint do compose de desenvolvimento (2025) | `eff7ee9`; `contexto/slack/arquitetura.md:177` — "compose de dev agora espera o postgres e roda migrate e seed sozinho na primeira subida" | não | sim | sim | Ambiente de desenvolvimento. |
| Atualização do RDS e versões do Postgres (2022 a 2024) | `ea99585`, `3962b4f`, `c83bd4a`; `contexto/slack/arquitetura.md:159` — "atualização do RDS agendada pra quinta 22h, uns 10 min de indisponibilidade" | não | sim | sim | Rotina de operação. |

Fora dessas, os demais commits do histórico são funcionalidade, correção de bug, teste, documentação, layout ou configuração de ambiente, e também não são matéria de ADR.

## O que ainda falta saber

Motivos, alternativas ou consequências que nenhuma fonte respondeu. Cada item está marcado como Needs Input na ADR correspondente.

- [ADR-001](ADR-001-monolito-laravel-com-telas-em-blade.md): consequências observadas depois de 2019.
- [ADR-002](ADR-002-isolamento-por-schema-postgresql-por-clinica.md): avaliação de custo do modelo feita em 2019.
- [ADR-003](ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md): por que um comando agendado, e que alternativas existiram.
- [ADR-004](ADR-004-implantacao-numa-vps-unica.md): por que uma VPS única, alternativas e avaliação enquanto vigorou.
- [ADR-006](ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md): medição de faltas depois do SMS.
- [ADR-007](ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md): alternativas e consequências negativas.
- [ADR-008](ADR-008-api-rest-versionada-na-url.md): comparação entre REST e GraphQL, e consequências negativas.
- [ADR-009](ADR-009-token-opaco-do-sanctum-na-api.md): avaliação depois de 2021.
- [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md): motivo, alternativas e data exata da decisão.
- [ADR-011](ADR-011-anexos-no-s3-com-url-temporaria.md) e [ADR-012](ADR-012-sessoes-no-redis.md): alternativas consideradas e consequências negativas; na ADR-012, a decisão sobre o cache.
- [ADR-013](ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md): consequências negativas.
- [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md): resultado do ensaio e duração da janela de migração.
- [ADR-015](ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md): data exata da decisão e avaliação posterior.
- [ADR-016](ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md): medição depois da entrada em todas as clínicas.

## Retrato do sistema atual

As ADRs registram o que foi decidido. O sistema como ele está hoje está no [HLD](../HLD.md), com os diagramas C4 em [`docs/c4/`](../c4/).
