# HLD: Horalis, retrato do sistema atual

High Level Design da Horalis como ela está no HEAD do repositório base, o commit `683762f`. Foi conferido no código em 2026-12-08. Cada afirmação abaixo sai de um arquivo citado ou de um rastro citado. O repositório não guarda a infraestrutura de produção: o que só aparece em rastro está dito como tal. As escolhas que têm uma ADR em vigor estão linkadas; o que já deixou de existir está reunido no fim, em "Histórico". Os diagramas dos três níveis C4 deste retrato são o [C1, contexto](c4/horalis-c1.puml), o [C2, containers](c4/horalis-c2.puml) e o [C3, componentes da aplicação](c4/horalis-c3.puml).

## Objetivo técnico

A Horalis é um monólito em PHP 8.2 com Laravel 10 que serve, no mesmo processo:

- o painel da equipe da clínica, com as telas renderizadas no servidor em Blade e sem build de JavaScript ([ADR-001](adrs/ADR-001-monolito-laravel-com-telas-em-blade.md));
- a API REST `/api/v1`, em JSON, para o app do paciente ([ADR-008](adrs/ADR-008-api-rest-versionada-na-url.md)).

É um sistema multi-clínica: uma instalação atende a todas as clínicas, com os dados separados por `tenant_id` ([ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)). Além do painel e da API, o sistema envia lembretes de consulta por WhatsApp e SMS ([ADR-016](adrs/ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)) e guarda os anexos dos agendamentos em armazenamento de objetos ([ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md)).

Ficam fora deste repositório o app do paciente e a infraestrutura de produção.

## Arquitetura geral

**Estilo.** Monólito implantado como uma imagem só, que roda em três papéis: aplicação (PHP-FPM), worker de filas e agendador. Os três sobem a partir do mesmo `docker/Dockerfile` e do mesmo `docker-compose.yml`.

```
navegador da equipe ──HTTPS──▶ balanceador ──▶ nginx ──FastCGI──▶ aplicação (PHP-FPM, Laravel 10)
app do paciente ──HTTPS, JSON─┘                                              ├─PDO (pgsql)──▶ PostgreSQL
                                                                            ├─predis───────▶ Redis (sessão, cache, fila)
agendador ──a cada 10 min──▶ lembretes:enfileirar ──predis──▶ fila notificacoes ──▶ worker ──HTTPS──▶ WhatsApp Cloud API, Twilio
aplicação e worker ──HTTPS──▶ Sentry            aplicação ──HTTPS──▶ armazenamento de objetos (anexos)
```

**Camadas.** Não há separação física em serviços: rotas, controladores, regras e modelos moram em `app/`, organizados por assunto (`app/Agenda/`, `app/Anexos/`, `app/Criptografia/`, `app/Lembretes/`, `app/Tenancy/`). A única fronteira de processo é a fila: o envio de lembretes sai do pedido HTTP e roda no worker ([ADR-005](adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md)).

**Dados e estado.** Todo o estado fica fora do processo da aplicação:

- PostgreSQL guarda os dados de todas as clínicas ([ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md));
- Redis guarda a sessão ([ADR-012](adrs/ADR-012-sessoes-no-redis.md)), o cache e a fila ([ADR-005](adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md));
- o armazenamento de objetos guarda os anexos ([ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md)).

**Ambientes.** No repositório há só o ambiente de desenvolvimento, com sete serviços no `docker-compose.yml`: nginx, aplicação, worker, agendador, PostgreSQL 16, Redis 7.2 e um simulador de S3. A produção roda na AWS ([ADR-010](adrs/ADR-010-migracao-da-vps-para-a-aws.md)) e não está no repositório; o que se sabe dela vem do postmortem de 2022:

- `docs/postmortems/2022-04-12-deploy-travado.md:27` — "Postgres gerenciado na AWS (RDS), uma instância"
- `docs/postmortems/2022-04-12-deploy-travado.md:28` — "Duas instâncias da aplicação Laravel atrás de um balanceador."
- `docs/postmortems/2022-04-12-deploy-travado.md:29` — "Um contêiner de worker para as filas."
- `docs/postmortems/2022-04-12-deploy-travado.md:30` — "Redis gerenciado (ElastiCache) para fila e sessões."
- `docs/postmortems/2022-04-12-deploy-travado.md:32` — "O deploy é feito pela pipeline". Segundo o mesmo rastro, a pipeline atualiza o código nas instâncias, roda as migrations e reinicia o worker; a ordem descrita em 2022 era código primeiro e migration depois.

## Componentes

Componentes do container da aplicação, com o código onde cada um mora.

| Componente | Onde | Responsabilidade |
|---|---|---|
| Front controller e middleware | `app/Http/Kernel.php`, `app/Providers/RouteServiceProvider.php` | Pilha HTTP global (proxies, CORS, manutenção, tamanho do pedido), grupos `web` (sessão, CSRF) e `api` (limitação de 60 requisições por minuto), atalhos `auth` e `tenant` |
| Painel | `routes/web.php`, `app/Http/Controllers/`, `resources/views/` | Telas em Blade: agenda, criar agendamento, mudar status, anexos, pacientes, profissionais, lista de espera |
| Login da equipe | `app/Http/Controllers/Auth/LoginController.php` | E-mail e senha; regenera a sessão no login |
| API v1 | `routes/api.php`, `app/Http/Controllers/Api/V1/`, `app/Http/Resources/AgendamentoResource.php` | Emissão de token, horários livres, listar, criar, reagendar e cancelar agendamentos |
| Tenancy | `app/Tenancy/`, `app/Http/Middleware/IdentificarTenant.php` | Guarda a clínica da requisição e aplica o escopo global por `tenant_id` ([ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)) |
| Agenda | `app/Agenda/Disponibilidade.php`, `config/feriados.php` | Horários livres de um profissional para um serviço, conflitos de horário e dias bloqueados; usada pelo painel e pela API |
| Modelos | `app/Models/` | `Tenant`, `User`, `Paciente`, `Profissional`, `Servico`, `Disponibilidade`, `Bloqueio`, `Agendamento`, `Anexo`, `ListaEspera` |
| Eventos | `app/Events/AgendamentoStatusAlterado.php`, `app/Listeners/` | Mudança de status do agendamento dispara dois listeners: registro em log e aviso à lista de espera quando há cancelamento |
| Lembretes | `app/Console/Commands/EnfileirarLembretes.php`, `app/Jobs/EnviarLembreteAgendamento.php`, `app/Lembretes/` | Seleciona os agendamentos, enfileira um job por lembrete e envia pela cadeia de canais ([ADR-005](adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md), [ADR-007](adrs/ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md)) |
| Canais de lembrete | `app/Lembretes/Canais/WhatsAppCloud.php`, `app/Lembretes/Canais/SmsTwilio.php`, `app/Lembretes/FabricaDeCanais.php`, `app/Lembretes/CanalComFallback.php` | WhatsApp pela Cloud API ([ADR-015](adrs/ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md)), com SMS ([ADR-006](adrs/ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md)) como alternativa ([ADR-016](adrs/ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)); em ambiente sem credenciais, um canal de log no lugar |
| Anexos | `app/Anexos/ArmazenamentoAnexos.php` | Grava no armazenamento de objetos e gera a URL temporária de 10 minutos ([ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md)) |
| Criptografia de campos | `app/Criptografia/HashCpf.php` e os casts dos modelos | CPF e notas clínicas criptografados por campo e hash com chave para a busca ([ADR-013](adrs/ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md)) |
| Console | `app/Console/Kernel.php` | Agenda `lembretes:enfileirar` a cada 10 minutos, sem sobreposição; carrega os comandos de `app/Console/Commands/` |
| Erros | `app/Exceptions/Handler.php` | Reporta exceção não tratada ao Sentry |
| Validação | `app/Rules/Cpf.php` | Regra de CPF com dígitos verificadores |

## Fluxo de requisição

**Painel.**

1. O navegador da equipe faz um pedido HTTPS. Em produção ele chega pelo balanceador e pelo nginx; no ambiente de desenvolvimento, pelo nginx do compose, que repassa o PHP ao container da aplicação por FastCGI (`docker/nginx/default.conf`).
2. A pilha global roda primeiro; o grupo `web` abre a sessão (no Redis), aplica CSRF e liga o cache de erro de validação (`app/Http/Kernel.php`).
3. As rotas do painel exigem os atalhos `auth` e `tenant` (`routes/web.php`). O atalho `tenant` identifica a clínica pelo usuário logado e a guarda no contexto da requisição; sem usuário, responde 401; sem clínica, 403 (`app/Http/Middleware/IdentificarTenant.php`).
4. O controlador consulta os modelos, que já vêm filtrados pela clínica pelo escopo global, e devolve a view Blade.

**API.**

1. O app do paciente pede um token: `POST /api/v1/auth/token` recebe e-mail, senha, o slug da clínica e o nome do dispositivo, e devolve um token opaco do Sanctum, do tipo Bearer ([ADR-009](adrs/ADR-009-token-opaco-do-sanctum-na-api.md)). Credencial inválida responde 422 (`app/Http/Controllers/Api/V1/AuthController.php`).
2. As demais rotas exigem `auth:sanctum` e `tenant` e passam pela limitação de 60 requisições por minuto, por usuário ou por IP (`routes/api.php`, `app/Providers/RouteServiceProvider.php`).
3. Criar agendamento roda dentro de uma transação, trava a linha do profissional, confere conflito e horário livre e responde 201; horário recém-ocupado responde 409 e horário fora da agenda, 422 (`app/Http/Controllers/Api/V1/AgendamentoController.php`).

**Lembrete.**

1. O agendador roda `schedule:work` e dispara `lembretes:enfileirar` a cada 10 minutos, sem sobreposição (`app/Console/Kernel.php`).
2. O comando percorre as clínicas, pega os agendamentos das próximas 24 horas que ainda não receberam lembrete e, para cada um, grava uma trava no cache de uma hora e despacha o job `EnviarLembreteAgendamento` (`app/Console/Commands/EnfileirarLembretes.php`).
3. O worker consome a fila `notificacoes` no Redis e executa o job, que usa o canal de lembrete injetado: WhatsApp para quem aceitou, com SMS como alternativa se falhar (`app/Jobs/EnviarLembreteAgendamento.php`, `app/Lembretes/CanalComFallback.php`).
4. O job grava a data do envio no agendamento e não reenvia.

**Anexo.**

1. O painel recebe o upload, grava o arquivo no armazenamento de objetos no caminho `tenants/{clínica}/agendamentos/{agendamento}/{uuid}` e registra os metadados (`app/Anexos/ArmazenamentoAnexos.php`).
2. O download passa pelo painel, que confere o login e redireciona para uma URL temporária, válida por 10 minutos.

**Subida do ambiente de desenvolvimento.** O entrypoint espera o banco, roda as migrations e o seed antes de liberar o PHP-FPM (`docker/entrypoint.sh`).

## Modelo de dados

Banco PostgreSQL, um schema, com a coluna `tenant_id` em todas as tabelas de clínica ([ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)). Tabelas no HEAD, a partir de `database/migrations/`:

| Tabela | Para quê | Campos relevantes |
|---|---|---|
| `tenants` | As clínicas | nome, slug, fuso horário |
| `users` | Equipe que entra no painel | `tenant_id`, nome, e-mail único, senha, papel (admin, recepção ou profissional) |
| `profissionais`, `servicos` | Profissionais e serviços da clínica | serviço tem a duração em minutos |
| `disponibilidades`, `bloqueios` | Agenda de cada profissional e dias sem atendimento | bloqueio pode ter data de fim |
| `pacientes` | Pacientes da clínica | CPF criptografado, hash do CPF, senha de acesso ao app, telefone, aceite de WhatsApp ([ADR-013](adrs/ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md)) |
| `agendamentos` | Consultas | paciente, profissional, serviço, início, fim, status (agendado, confirmado, cancelado, faltou, realizado), convênio, link de teleconsulta, notas clínicas criptografadas, data do lembrete enviado |
| `anexos` | Arquivos dos agendamentos | caminho no armazenamento, nome original, tipo, tamanho |
| `lista_espera` | Pedidos de horário quando não há vaga | data desejada, profissional, data do aviso |
| `personal_access_tokens` | Tokens do Sanctum | tokenável, data de expiração |
| `failed_jobs` | Jobs que falharam | uuid |

Sessão, cache e fila não têm tabela: ficam no Redis. Há uma tabela de redefinição de senha, `password_resets`, mas nenhuma rota do HEAD a usa.

## Interfaces públicas

**Painel** (`routes/web.php`), após login, exceto as duas primeiras:

| Método e caminho | Uso |
|---|---|
| `GET /health` | Sondagem; devolve JSON com o status |
| `GET /login`, `POST /login`, `POST /logout` | Entrada e saída da equipe |
| `GET /agenda` | Agenda do dia |
| `GET /agendamentos/novo`, `POST /agendamentos` | Criar agendamento |
| `PATCH /agendamentos/{id}/status` | Mudar status |
| `POST /agendamentos/{id}/anexos`, `GET /anexos/{id}` | Enviar e baixar anexo |
| `GET /pacientes`, `GET /pacientes/busca`, `GET /pacientes/{id}`, `POST /pacientes` | Pacientes |
| `GET /profissionais` | Profissionais |
| `GET /lista-espera` | Lista de espera |

**API v1** (`routes/api.php`), JSON, com token Bearer, exceto a primeira:

| Método e caminho | Uso |
|---|---|
| `POST /api/v1/auth/token` | Troca credenciais por um token |
| `GET /api/v1/horarios` | Horários livres de um profissional para um serviço em um dia |
| `GET /api/v1/agendamentos` | Agendamentos do paciente, 20 por página |
| `POST /api/v1/agendamentos` | Cria; com `reagendar_de`, cancela o anterior e cria outro |
| `DELETE /api/v1/agendamentos/{id}` | Cancela |

A versão está no caminho ([ADR-008](adrs/ADR-008-api-rest-versionada-na-url.md)); não há `/api/v2` no HEAD.

**Saídas para terceiros.**

| Destino | Protocolo | Onde |
|---|---|---|
| WhatsApp Cloud API, da Meta | HTTPS, chamada única por lembrete com template aprovado ([ADR-015](adrs/ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md)) | `app/Lembretes/Canais/WhatsAppCloud.php` |
| Twilio | HTTPS, com autenticação básica | `app/Lembretes/Canais/SmsTwilio.php` |
| Sentry | HTTPS | `app/Exceptions/Handler.php` |

**Linha de comando.**

| Comando | Uso |
|---|---|
| `lembretes:enfileirar` | Enfileira lembretes das próximas 24 horas |
| `relatorios:faltas` | Taxa de faltas por profissional em um mês, por clínica (`app/Console/Commands/RelatorioFaltas.php`) |
| `pacientes:criptografar` | Converte CPF e notas clínicas gravados antes da criptografia por campo (`app/Console/Commands/CriptografarDadosPacientes.php`) |

## Escalabilidade

- **Aplicação sem estado local.** Sessão, cache, fila e arquivos ficam fora do processo ([ADR-005](adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md), [ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md), [ADR-012](adrs/ADR-012-sessoes-no-redis.md)). Em produção, em 2022, eram duas instâncias atrás de um balanceador (rastro citado em "Arquitetura geral").
- **Concorrência na marcação.** A criação pela API usa transação, trava a linha do profissional e confere o conflito antes de gravar (`app/Http/Controllers/Api/V1/AgendamentoController.php`).
- **Fila.** Um worker consome as filas `notificacoes` e `default`; o job tenta 3 vezes, com espera de 30, 120 e 300 segundos, e limite de 30 segundos por tentativa, contra 60 segundos do worker (`app/Jobs/EnviarLembreteAgendamento.php`, `docker-compose.yml`).
- **Lembretes.** A seleção percorre clínica a clínica a cada 10 minutos e usa uma trava de uma hora por agendamento para não duplicar (`app/Console/Commands/EnfileirarLembretes.php`).
- **Limites conhecidos.** Banco e Redis são um só; a migração de 2022 acabou com o tempo de migration proporcional ao número de clínicas ([ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)). Em fevereiro de 2025 eram 900 clínicas ativas: `contexto/slack/geral.md:125` — "chegamos a 900 clínicas ativas". O limite de upload é 20 MB no nginx e no PHP (`docker/nginx/default.conf`, `docker/php/horalis.ini`). A API aceita 60 requisições por minuto por usuário ou IP.

## Segurança

**Equipe.** Login por e-mail e senha, com sessão em cookie (`http_only`, `same_site lax`; o atributo seguro depende de variável de ambiente) e senha com bcrypt de 12 rodadas (`config/session.php`, `config/hashing.php`, `app/Http/Controllers/Auth/LoginController.php`). O grupo `web` aplica CSRF.

**Paciente.** Token opaco do Sanctum, um por dispositivo, obtido com a senha cadastrada pela equipe ([ADR-009](adrs/ADR-009-token-opaco-do-sanctum-na-api.md)). Cada paciente só alcança os próprios agendamentos (`app/Http/Controllers/Api/V1/AgendamentoController.php`).

**Isolamento entre clínicas.** Os modelos usam o escopo global que filtra por `tenant_id` e preenchem o campo na criação; o contexto vem do usuário autenticado (`app/Tenancy/`, [ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)). Há teste de isolamento na suíte (`tests/Feature/Tenancy/IsolamentoEntreClinicasTest.php`).

**Dados sensíveis.** CPF e notas clínicas são gravados criptografados e a busca por CPF usa um hash com chave ([ADR-013](adrs/ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md)). A regra de CPF valida os dígitos (`app/Rules/Cpf.php`).

**Anexos.** O download passa pelo login e usa URL temporária de 10 minutos ([ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md)).

**Credenciais de terceiros.** Vêm de variáveis de ambiente (`config/lembretes.php`, `config/sentry.php`). A imagem roda como usuário sem privilégios (`docker/Dockerfile`).

## Observabilidade

- **Erros.** O manipulador de exceções reporta ao Sentry o que não foi tratado (`app/Exceptions/Handler.php`); a configuração liga relatório de erros, rastros e contexto por variáveis (`config/sentry.php`).
- **Logs.** O canal vem da variável de ambiente `LOG_CHANNEL` (`config/logging.php`); no ambiente de desenvolvimento sai na saída de erro padrão. Mudança de status do agendamento, aviso à lista de espera e falha de canal deixam registro em log (`app/Listeners/RegistrarMudancaDeStatus.php`, `app/Listeners/AvisarListaEspera.php`, `app/Lembretes/CanalComFallback.php`).
- **Sondagem.** `GET /health` devolve o status, sem checar dependências (`routes/web.php`).
- **Fila.** Jobs que falham vão para a tabela `failed_jobs` (`config/queue.php`).
- **Fora do repositório.** Não há no HEAD configuração de agregação de logs nem de métricas.

## Riscos

Problemas e pontos de atenção encontrados na leitura do HEAD. São observações para o time, não decisões.

| Risco | Evidência no HEAD |
|---|---|
| Nenhuma rota nem controlador do painel restringe ação por papel: os três papéis existem no modelo, mas qualquer usuário da clínica autenticado alcança tudo do painel | `app/Models/User.php` define os papéis; `routes/web.php` só exige `auth` e `tenant`; a view do painel apenas exibe o papel (`resources/views/layouts/painel.blade.php`) |
| O aplicativo não confia em nenhum proxy, embora a produção rode atrás de um balanceador | `app/Http/Middleware/TrustProxies.php` com a lista de proxies vazia; o commit `40d1dc9` desfez a configuração que o commit `69b2887` tinha posto |
| O token do paciente é emitido sem expiração | `app/Http/Controllers/Api/V1/AuthController.php` não passa validade; `config/sanctum.php` com expiração nula |
| Não há comando para criar clínica no HEAD; as únicas criações estão nos seeders de desenvolvimento | `app/Console/Commands/`; `database/seeders/` |
| A infraestrutura de produção não está no repositório: pipeline, balanceador e serviços gerenciados só aparecem em rastro de 2022 | `docs/postmortems/2022-04-12-deploy-travado.md` |
| Redefinição de senha não está exposta: a tabela existe, a rota não | `database/migrations/2014_10_12_100000_create_password_resets_table.php`, `routes/web.php` |
| CORS em aberto para os caminhos da API, na configuração padrão do framework | `config/cors.php` |
| Os lembretes dependem de dois provedores externos; a cadeia cobre falha do WhatsApp com o SMS, mas não o contrário | `app/Lembretes/CanalComFallback.php`, `config/lembretes.php` |
| O documento de arquitetura de 2019 descreve um sistema que não existe mais | `docs/ARQUITETURA.md`; ver "Histórico" |

## Histórico

O que o código já não tem, para ninguém tratar como atual. Cada item tem a ADR que o substituiu.

| Já não existe | Foi substituído por |
|---|---|
| Um schema PostgreSQL por clínica, com o middleware `DefinirSchemaTenant` e os comandos `tenants:migrate` e `tenants:criar` | Schema único com `tenant_id`: [ADR-014](adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md) |
| Lembrete por e-mail enviado de forma síncrona pelo comando `lembretes:enviar` | Fila no Redis com worker: [ADR-005](adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md) |
| O canal de e-mail dos lembretes: deixou de ser o canal padrão em 2020 e o código foi removido em 2023, sem fonte que comente a remoção | SMS pelo Twilio ([ADR-006](adrs/ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md)); depois, WhatsApp como canal principal ([ADR-016](adrs/ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md)) |
| A busca com Scout e Meilisearch e o serviço de mailhog no compose | Não tiveram substituto |
| Anexos no disco local do servidor | Armazenamento de objetos: [ADR-011](adrs/ADR-011-anexos-no-s3-com-url-temporaria.md) |
| Sessão em arquivo | Sessão no Redis: [ADR-012](adrs/ADR-012-sessoes-no-redis.md) |
| Produção numa única VPS, com deploy por script | Migração para a AWS: [ADR-010](adrs/ADR-010-migracao-da-vps-para-a-aws.md) |
| SMS como único canal de lembrete | WhatsApp principal com SMS de fallback: [ADR-016](adrs/ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md) |
| Identificação da clínica pelo cabeçalho `X-Clinica` na API | Clínica pelo dono do token: [ADR-009](adrs/ADR-009-token-opaco-do-sanctum-na-api.md) |

## Fontes e limites

- **Código:** tudo o que cita um caminho de arquivo foi lido no HEAD `683762f`.
- **Rastros:** o que cita `docs/postmortems/2022-04-12-deploy-travado.md` ou `contexto/` descreve a produção como era em 2022; nenhuma fonte mais recente contradiz.
- **Não verificado:** o estado real da infraestrutura de produção hoje, o app do paciente e o contrato da API fora do código (a coleção do Postman citada no Slack não faz parte do repositório).
- **Decisões e motivos:** nas [ADRs](adrs/README.md).
