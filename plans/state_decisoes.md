# P001 — Censo de candidatos a decisão

Estado produzido na sessão `P001-S001`, em 2026-12-08. É o mapa de trabalho das sessões seguintes: relaciona tudo que parece decisão arquitetural no histórico e nos rastros, com a âncora de cada item. Não decide nada. A classificação é preliminar; a linha do tempo provada é da S002; o porquê, as divergências e o Needs Input são da S003.

## Como ler

Rastros e as siglas usadas daqui em diante:

| Sigla | Arquivo | Linhas lidas |
|---|---|---|
| A1 | `contexto/atas/2019-04-02-kickoff-tecnico.md` | 85 |
| A2 | `contexto/atas/2022-05-20-reuniao-tenancy.md` | 88 |
| E1 | `contexto/emails/2022-05-03-dpo-criptografia.md` | 65 |
| S1 | `contexto/slack/arquitetura.md` | 178 |
| S2 | `contexto/slack/geral.md` | 127 |
| D1 | `docs/ARQUITETURA.md` | 70 |
| P1 | `docs/postmortems/2022-04-12-deploy-travado.md` | 87 |

`S1:12-35` significa linhas 12 a 35 de `contexto/slack/arquitetura.md`. Além dos sete rastros, li `contexto/LEIA-ME.md` (20 linhas), que é a nota de Camila Rocha sobre o material.

- **Candidatos (C01 a C26):** itens que podem ser decisão arquitetural. A linha "Preliminar" diz o quanto o censo acredita nisso.
- **Não candidatos (N0 a N11):** commits que não são decisão arquitetural, agrupados pelo motivo.
- **Cobertura:** os 163 commits do base (até `683762f`) aparecem uma vez cada, ou num candidato ou numa categoria de não candidato. As tabelas de commits foram geradas por comando a partir do git, não digitadas à mão.

## 1. Resumo

- 163 commits mapeados: 71 em candidatos e 92 em não candidatos.
- 26 candidatos. C15, C25 e C26 não têm commit exclusivo: apoiam-se em commit compartilhado com outro candidato ou só em rastro.
- Catorze candidatos têm motivo ou alternativa registrados em rastro: C01, C02, C03, C08, C09, C10, C11, C12, C16, C17, C18, C19, C21 e C22.
- Doze candidatos não têm motivo nem alternativa em rastro: C04, C05, C06, C07, C13, C14, C15, C20, C23, C24, C25 e C26.
- Três candidatos foram desfeitos por outro: C02 (por C19), C03 (por C08) e C05 (por C16).

## 2. Candidatos

### C01 — Monolito Laravel com telas em Blade, sem front-end separado

- **O que mudou:** projeto Laravel 5.8 criado; os arquivos de front-end do skeleton foram removidos dois commits depois. Telas renderizadas no servidor em Blade.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `c5c258b` | 2019-04-01 | Rafael Lima | projeto inicial (laravel 5.8) | `.editorconfig`, `.env.example`, `.gitattributes` (+88 arquivos) |
| `92b00f0` | 2019-04-01 | Rafael Lima | remove frontend do skeleton, vamos de blade puro | `package.json`, `public/css/app.css`, `public/js/app.js` (+6 arquivos) |

- **Rastros:** A1:34 (decisão), A1:36-40 (motivos: o time domina PHP e Laravel; prazo de três meses; telas de formulário e listagem), A1:42-43 (alternativa: back-end em Node com SPA em React, descartada; pode ser revista se houver app ou front mais rico), D1:11, S1:81-82 (2021-02-17: "hoje tudo é Blade"; a API mora no mesmo monólito).
- **Preliminar:** candidata forte.
- **Para as próximas sessões:** confirmar no HEAD como está o painel; consequências negativas não aparecem em nenhuma fonte.

### C02 — Um schema PostgreSQL por clínica, com `search_path` trocado por middleware

- **O que mudou:** as tabelas de cada clínica passaram a morar num schema `clinica_<slug>`, com migrations da clínica em pasta separada, o comando `tenants:migrate` e o comando `tenants:criar`. O middleware `DefinirSchemaTenant` ajusta o `search_path` a cada requisição. Houve melhorias incrementais no comando entre 2019 e 2022.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `3b304c1` | 2019-05-06 | Rafael Lima | wip tenancy | `app/Models/Tenant.php`, `app/Models/User.php`, `app/Tenancy/GerenciadorSchemas.php` (+2 arquivos) |
| `7a4da6a` | 2019-05-08 | Rafael Lima | schema por clinica: migrations da clinica separadas e search_path no middleware | `app/Http/Kernel.php`, `app/Http/Middleware/DefinirSchemaTenant.php`, `app/Providers/AppServiceProvider.php` (+7 arquivos) |
| `797ec44` | 2019-05-10 | Rafael Lima | comando tenants:migrate | `app/Console/Commands/TenantsMigrate.php` |
| `a9fcba1` | 2019-05-14 | Juliana Prado | ajustes na agenda pra funcionar com o schema da clinica | `app/Http/Controllers/AgendamentoController.php`, `resources/views/layouts/painel.blade.php` |
| `47031f4` | 2019-05-17 | Rafael Lima | comando pra criar clinica nova (tenants:criar) | `app/Console/Commands/CriarTenant.php` |
| `6d40f5d` | 2019-11-05 | Rafael Lima | tenants:migrate mostra progresso | `app/Console/Commands/TenantsMigrate.php` |
| `827eee1` | 2020-12-02 | Rafael Lima | tenants:migrate segue se um schema falhar | `app/Console/Commands/TenantsMigrate.php` |
| `d2bbdab` | 2022-04-20 | Juliana Prado | chore: tenants:migrate registra no log o tempo de cada schema | `app/Console/Commands/TenantsMigrate.php` |

- **Rastros:** A1:55-60 (decisão, motivo da LGPD pela orientação do advogado, alternativa de coluna `clinica_id` descartada), A1:62, D1:21-37, S1:5-6, S1:94-95 (2021-02-18: tokens no schema da clínica e cabeçalho `X-Clinica`), P1:11, P1:27, P1:57, A2:12-17.
- **Preliminar:** candidata forte. Foi desfeita pela C19 (commit `827b1b7`).
- **Para as próximas sessões:** a janela vai de 2019-04-02 (ata) até o último ajuste do comando, `d2bbdab` (2022-04-20), ou até a remoção, `827b1b7` (2022-06-28). A S002 decide.

### C03 — Lembretes por e-mail enviados de forma síncrona por comando agendado

- **O que mudou:** o comando `lembretes:enviar`, chamado pelo cron a cada 10 minutos, envia o e-mail na hora e grava o envio.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `2187466` | 2019-06-04 | Rafael Lima | lembrete de consulta por email | `.env.example`, `app/Console/Commands/EnviarLembretes.php`, `app/Console/Kernel.php` (+4 arquivos) |
| `136dc02` | 2019-09-18 | Juliana Prado | testes do comando de lembrete | `tests/Feature/LembretesTest.php` |

- **Rastros:** A1:25 (no escopo do MVP), A1:50 (comando agendado no cron), D1:47-51, S1:7-8 ("por enquanto síncrono mesmo, são 3 clínicas").
- **Preliminar:** candidata forte. Foi desfeita pela C08.
- **Para as próximas sessões:** a decisão "comando agendado" está na ata de 2019-04-02; a implementação é de 2019-06-04.

### C04 — Login da equipe por e-mail e senha, com sessão do Laravel em arquivo

- **O que mudou:** login do painel com os controladores de autenticação padrão do Laravel.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `4cef92a` | 2019-04-08 | Rafael Lima | login do painel | `app/Http/Controllers/Auth/ForgotPasswordController.php`, `app/Http/Controllers/Auth/LoginController.php`, `app/Http/Controllers/Auth/RegisterController.php` (+11 arquivos) |

- **Rastros:** D1:57-59 (login por e-mail e senha; "A sessão é a padrão do Laravel, em arquivo"; papéis), A1:70 (autenticação com Rafael).
- **Preliminar:** dúvida. O login é funcionalidade. A sessão em arquivo aparece como padrão do framework, não como decisão. A troca para Redis é a C17.

### C05 — Anexos guardados no disco local do servidor

- **O que mudou:** upload de anexos no agendamento, com armazenamento em disco local e download controlado pelo Laravel.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `33e9bfb` | 2019-06-07 | Juliana Prado | upload de anexos no agendamento | `app/Http/Controllers/AgendaController.php`, `app/Http/Controllers/AnexoController.php`, `app/Models/Agendamento.php` (+6 arquivos) |

- **Rastros:** D1:53-55 (descrição), S1:116 (diagnóstico de 2021: "anexo vai pra storage/app/anexos, disco local do servidor").
- **Preliminar:** candidata. Foi desfeita pela C16. Motivo e alternativas de 2019 não aparecem em nenhuma fonte.

### C06 — Produção numa única VPS, com deploy por script

- **O que mudou:** deploy feito por script na VPS.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `48fa4b5` | 2019-06-25 | Rafael Lima | script de deploy na vps | `scripts/crontab`, `scripts/deploy.sh` |

- **Rastros:** A1:48-49, D1:61-65, S1:105 (fim da VPS em 2021-06). O commit que remove o script, `cad4e26`, está listado na C13.
- **Preliminar:** dúvida. Reúne duas coisas (onde roda e como é publicado) e o motivo não está registrado.

### C07 — Sentry para erros

- **O que mudou:** Sentry instalado no tratamento de exceções.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `2bc64ae` | 2019-09-10 | Rafael Lima | sentry | `.env.example`, `app/Exceptions/Handler.php`, `composer.json` (+1 arquivos) |

- **Rastros:** nenhum explica a adoção. P1:31, P1:65 e P1:84 mostram o uso em 2022.
- **Preliminar:** dúvida.

### C08 — Fila no Redis com worker dedicado para os lembretes

- **O que mudou:** o comando passou a só selecionar e despachar (`lembretes:enfileirar`); o envio saiu para o job `EnviarLembreteAgendamento`, na fila `notificacoes`, processado por um worker em contêiner próprio, com trava por agendamento.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `e4cf1d5` | 2020-02-12 | Marcos Teixeira | redis e worker no docker-compose | `.env.example`, `docker-compose.yml`, `docker/Dockerfile` (+2 arquivos) |
| `2fb26b9` | 2020-02-13 | Marcos Teixeira | job de envio do lembrete | `.env.example`, `app/Jobs/EnviarLembreteAgendamento.php`, `composer.json` (+2 arquivos) |
| `d79772d` | 2020-02-17 | Marcos Teixeira | lembretes:enviar vira lembretes:enfileirar | `README.md`, `app/Console/Commands/EnfileirarLembretes.php`, `app/Console/Commands/EnviarLembretes.php` (+2 arquivos) |
| `6252025` | 2020-02-19 | Marcos Teixeira | tabela de failed jobs | `database/migrations/2019_08_19_000000_create_failed_jobs_table.php` |
| `8142e75` | 2020-02-27 | Juliana Prado | evita lembrete duplicado na fila | `app/Console/Commands/EnfileirarLembretes.php` |

- **Rastros:** S1:12-44 (problema, três opções de driver, decisão e entrada no ar), P1:21, P1:29-30, P1:50, P1:68.
- **Preliminar:** candidata forte. Substitui a C03.

### C09 — SMS pelo Twilio como canal de lembrete, em canal único configurado no `.env`

- **O que mudou:** o SMS entrou como canal de lembrete, com provedor externo (Twilio), um canal para todas as clínicas configurado no ambiente.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `850b301` | 2020-03-10 | Rafael Lima | interface de canal pros lembretes | `app/Jobs/EnviarLembreteAgendamento.php`, `app/Lembretes/Canais/EmailCanal.php`, `app/Lembretes/CanalLembrete.php` (+3 arquivos) |
| `8aad430` | 2020-03-12 | Marcos Teixeira | canal de sms (twilio) | `app/Lembretes/Canais/SmsTwilio.php`, `app/Providers/AppServiceProvider.php`, `composer.json` (+1 arquivos) |
| `ecca671` | 2020-03-16 | Marcos Teixeira | config dos lembretes no env | `.env.example`, `config/lembretes.php` |
| `4c4d6a8` | 2020-05-06 | Marcos Teixeira | testes dos canais de lembrete | `tests/Unit/SmsTwilioTest.php` |
| `13eb367` | 2020-09-09 | Marcos Teixeira | corrige telefone sem ddd no sms | `app/Lembretes/Canais/SmsTwilio.php`, `app/Lembretes/Telefone.php`, `tests/Unit/TelefoneTest.php` |

- **Rastros:** S1:46-66 (problema das faltas, alternativa descartada, escolha do provedor, canal único), S1:162-169 (2024-03-12: instabilidade do Twilio), S2:85-97 (2023: WhatsApp e SMS).
- **Preliminar:** candidata forte.

### C10 — Interface `CanalLembrete` entre o job e os provedores

- **O que mudou:** o job deixou de chamar o provedor direto e passou a usar uma interface de canal; o e-mail virou uma implementação dela, o SMS outra, e depois o log (em dev) e o WhatsApp.
- **Commits:** o commit que cria a interface, `850b301` (2020-03-10), está listado na C09 por ter sido escrito no mesmo dia. Os demais:

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `8e6ba6a` | 2020-07-08 | Marcos Teixeira | canal log pros lembretes em dev | `.env.example`, `app/Lembretes/Canais/LogCanal.php`, `app/Providers/AppServiceProvider.php` (+1 arquivos) |

- **Rastros:** S1:55-57 ("o job não chama o Twilio direto"; "quando vier whatsapp é só mais uma"), S2:90-91 ("entrou como mais uma implementação do `CanalLembrete`"; "a interface de 2020 se pagou").
- **Preliminar:** dúvida quanto a ser decisão separada da C09.

### C11 — API REST para o app do paciente, versionada na URL, dentro do monólito

- **O que mudou:** endpoints da API em `routes/api.php`, com a versão no caminho (`/api/v1`).
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `c1f87bc` | 2021-03-09 | Beatriz Nogueira | feat(api): horários livres do profissional | `app/Http/Controllers/Api/V1/HorarioController.php`, `routes/api.php` |
| `5d1b376` | 2021-03-11 | Beatriz Nogueira | feat(api): agendamentos do paciente | `app/Http/Controllers/Api/V1/AgendamentoController.php`, `app/Http/Resources/AgendamentoResource.php`, `routes/api.php` |
| `b267361` | 2021-03-17 | Beatriz Nogueira | feat(api): cancelamento pelo app | `app/Http/Controllers/Api/V1/AgendamentoController.php`, `routes/api.php` |
| `4f09b9c` | 2021-03-23 | Beatriz Nogueira | test(api): endpoints da v1 | `tests/Feature/Api/AgendamentosTest.php` |

- **Rastros:** S1:80-87 (escopo, REST com versão na URL, alternativa da versão no cabeçalho), S1:96-101 (contrato no Postman; entrada em produção), S1:155, S1:157 (app 3.0 continua na v1), D1:69 (plano de 2019 para API GraphQL), P1:20.
- **Preliminar:** candidata forte.

### C12 — Autenticação da API por token opaco do Sanctum, em vez de JWT

- **O que mudou:** login do paciente por token, com a tabela de tokens no schema da clínica e identificação da clínica pelo aplicativo no login.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `4381c6b` | 2021-03-02 | Beatriz Nogueira | feat(api): instala sanctum | `app/Http/Kernel.php`, `composer.json`, `config/sanctum.php` (+2 arquivos) |
| `e75f608` | 2021-03-04 | Beatriz Nogueira | feat(api): login do paciente por token | `app/Http/Controllers/Api/V1/AuthController.php`, `app/Http/Middleware/DefinirSchemaTenant.php`, `app/Models/Paciente.php` (+2 arquivos) |

- **Rastros:** S1:88-93 (JWT proposto e descartado; Sanctum escolhido), S1:94-95 (tokens no schema da clínica e cabeçalho `X-Clinica`).
- **Preliminar:** candidata forte.
- **Para as próximas sessões:** o commit `9356b12` (2022-07-12, listado na C19) mudou a identificação para o dono do token.

### C13 — Migração da VPS para a AWS

- **O que mudou:** produção passou a rodar na AWS, com RDS, ElastiCache, aplicação e worker; a aplicação foi ajustada para rodar atrás do balanceador; o script de deploy da VPS foi removido.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `69b2887` | 2021-05-11 | Rafael Lima | chore: configuração para rodar atrás do load balancer | `.env.example`, `app/Http/Middleware/TrustProxies.php` |
| `cad4e26` | 2021-06-08 | Thiago Fonseca | chore: remove script de deploy da vps | `README.md`, `scripts/crontab`, `scripts/deploy.sh` (+1 arquivos) |

- **Rastros:** S1:103-107 (anúncio em 2021-06-07), P1:25-32 (contexto de infraestrutura em 2022-04), E1:20 (banco na AWS com criptografia de disco).
- **Preliminar:** candidata forte. Nenhuma fonte diz por que nem quais alternativas foram consideradas. A data da decisão não está registrada: o primeiro indício é o commit `69b2887` (2021-05-11).

### C14 — Scheduler em contêiner próprio

- **O que mudou:** o agendador passou a rodar em contêiner separado no compose.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `d93c79b` | 2021-06-15 | Thiago Fonseca | feat(infra): scheduler em contêiner próprio | `docker-compose.yml` |

- **Rastros:** nenhum direto. D1:18 e D1:49 descrevem o cron na VPS antes da mudança.
- **Preliminar:** dúvida.

### C15 — Duas instâncias da aplicação atrás do balanceador

- **O que mudou:** uma segunda instância da aplicação entrou atrás do balanceador, foi retirada no dia seguinte por causa dos anexos e das sessões, e voltou depois da mudança para S3 e Redis.
- **Commits:** nenhum exclusivo. O commit `69b2887` (2021-05-11, listado na C13) prepara a aplicação para rodar atrás do balanceador.
- **Rastros:** S1:113-120, S1:131-132, P1:18, P1:28.
- **Preliminar:** dúvida. É o gatilho da C16 e da C17.

### C16 — Anexos no S3, com download por URL temporária

- **O que mudou:** os anexos passaram para um bucket S3; o download passou a ser por URL temporária; um comando copiou os arquivos do disco local.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `72295a3` | 2021-08-10 | Thiago Fonseca | feat: disco s3 e serviço s3 local no compose | `.env.example`, `composer.json`, `docker-compose.yml` |
| `1eec607` | 2021-08-11 | Juliana Prado | feat: anexos no s3 com url temporária | `.env.example`, `app/Anexos/ArmazenamentoAnexos.php`, `app/Http/Controllers/AnexoController.php` (+1 arquivos) |
| `220dd2e` | 2021-08-12 | Thiago Fonseca | chore: comando para migrar anexos locais para o s3 | `app/Console/Commands/MigrarAnexosParaS3.php` |
| `6ac7756` | 2021-08-24 | Juliana Prado | fix: content-type dos anexos | `app/Anexos/ArmazenamentoAnexos.php` |
| `e1f518b` | 2021-09-14 | Marcos Teixeira | test: anexos com storage fake | `tests/Feature/AnexoTest.php` |

- **Rastros:** S1:114-116 (problema), S1:121 (decisão), S1:123 (bucket e permissões), S1:125 (serviço S3 local no compose), S1:127-134 (execução).
- **Preliminar:** candidata forte. Substitui a C05. Alternativas consideradas não estão registradas.

### C17 — Sessões no Redis

- **O que mudou:** a sessão passou do arquivo para o Redis, na conexão já existente.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `4e96d46` | 2021-08-17 | Thiago Fonseca | feat: sessões no redis | `.env.example`, `config/cache.php`, `config/session.php` |

- **Rastros:** S1:117-118 (problema), S1:122 (decisão), S1:126, S1:131, P1:30.
- **Preliminar:** candidata forte. Alternativas consideradas não estão registradas.

### C18 — Criptografia de CPF e notas clínicas por campo, com `cpf_hash` para a busca

- **O que mudou:** os campos passaram a ser gravados criptografados pela aplicação; uma coluna de hash com chave manteve a busca por CPF; um comando converteu os dados existentes.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `1be1d22` | 2022-05-10 | Rafael Lima | feat: criptografia de cpf e notas clínicas | `app/Http/Controllers/AgendamentoController.php`, `app/Models/Agendamento.php`, `app/Models/Paciente.php` (+3 arquivos) |
| `98ff77d` | 2022-05-12 | Juliana Prado | feat: busca de paciente por cpf com hash | `.env.example`, `app/Criptografia/HashCpf.php`, `app/Http/Controllers/PacienteController.php` (+7 arquivos) |
| `1896d92` | 2022-05-17 | Rafael Lima | chore: comando para criptografar dados existentes | `app/Console/Commands/CriptografarDadosPacientes.php` |
| `0b019de` | 2022-05-24 | Marcos Teixeira | test: criptografia de campos e busca por cpf | `tests/Feature/CriptografiaTest.php`, `tests/Unit/HashCpfTest.php` |

- **Rastros:** E1:16-26 (orientação da DPO em quatro pontos), E1:52 (adesão de Rafael em 2022-05-04), E1:65, A2:64-72 (condição para a unificação; em produção desde 17/05).
- **Preliminar:** candidata forte. É a condição da C19.

### C19 — Schema único com `tenant_id` e escopo global

- **O que mudou:** as tabelas da clínica passaram para o schema `public` com `tenant_id`; os models ganharam escopo global; um middleware identifica a clínica da requisição; um comando copiou os dados dos schemas; o schema por clínica foi removido.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `396964c` | 2022-06-07 | Rafael Lima | feat: escopo global de tenant nos models | `app/Models/Agendamento.php`, `app/Models/Anexo.php`, `app/Models/Bloqueio.php` (+9 arquivos) |
| `e75b0d0` | 2022-06-08 | Rafael Lima | feat: middleware IdentificarTenant | `app/Http/Controllers/Controller.php`, `app/Http/Kernel.php`, `app/Http/Middleware/IdentificarTenant.php` (+1 arquivos) |
| `08fab1a` | 2022-06-09 | Marcos Teixeira | feat: tabelas da clínica no schema public com tenant_id | `database/migrations/2019_04_10_103000_create_profissionais_table.php`, `database/migrations/2019_04_10_103100_create_servicos_table.php`, `database/migrations/2019_04_12_164500_create_disponibilidades_table.php` (+13 arquivos) |
| `f60eb60` | 2022-06-14 | Rafael Lima | chore: comando para copiar os dados dos schemas | `app/Console/Commands/UnificarSchemas.php` |
| `f61f605` | 2022-06-21 | Marcos Teixeira | test: isolamento entre clínicas | `app/Models/Tenant.php`, `database/factories/TenantFactory.php`, `database/factories/UserFactory.php` (+8 arquivos) |
| `827b1b7` | 2022-06-28 | Rafael Lima | refactor: remove schema por clínica | `app/Anexos/ArmazenamentoAnexos.php`, `app/Console/Commands/CriarTenant.php`, `app/Console/Commands/CriptografarDadosPacientes.php` (+23 arquivos) |
| `9356b12` | 2022-07-12 | Beatriz Nogueira | fix(api): tenant identificado pelo dono do token | `app/Http/Kernel.php`, `app/Http/Middleware/IdentificarTenantPorCabecalho.php`, `routes/api.php` (+4 arquivos) |
| `d7a7363` | 2022-08-09 | Thiago Fonseca | chore: remove comandos de migração já executados | `app/Console/Commands/MigrarAnexosParaS3.php`, `app/Console/Commands/UnificarSchemas.php`, `config/filesystems.php` |
| `e5cb391` | 2024-09-10 | Camila Rocha | test: middleware de tenant | `tests/Feature/Tenancy/IdentificarTenantTest.php` |

- **Rastros:** P1:80 (ação do postmortem), E1:14 (consulta à DPO), A2 inteiro (quatro opções avaliadas em 2022-05-20), S1:145-148 (ação do postmortem e janela de migração), S2:25-33 (bug de fuso vindo "na reescrita do comando na unificação"), S2:103-105.
- **Preliminar:** candidata forte. Substitui a C02. Depende da C18.
- **Para as próximas sessões:** possível divergência de motivo. A2:62 diz que a economia de infra "não foi motivo da escolha"; em S2:103-105 (2023-10-17) a unificação é atribuída à economia no RDS.

### C20 — Evento de mudança de status do agendamento e listeners

- **O que mudou:** mudança de status passou a disparar um evento; um listener registra as mudanças.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `8aad4ed` | 2022-10-04 | Marcos Teixeira | feat: evento de mudança de status do agendamento | `app/Events/AgendamentoStatusAlterado.php`, `app/Http/Controllers/AgendamentoController.php`, `app/Http/Controllers/Api/V1/AgendamentoController.php` (+2 arquivos) |
| `9c5c3ab` | 2022-10-06 | Marcos Teixeira | feat: listener registra mudanças de status no log | `app/Listeners/RegistrarMudancaDeStatus.php`, `app/Providers/EventServiceProvider.php` |

- **Rastros:** nenhum. O commit `3f24942` (lista de espera avisada no cancelamento, categoria N1) usa o evento.
- **Preliminar:** dúvida.

### C21 — Busca de pacientes com Laravel Scout e Meilisearch

- **O que mudou:** teste de duas semanas com Scout e Meilisearch, revertido em seguida.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `a08461f` | 2023-05-16 | Marcos Teixeira | feat: busca de pacientes com scout (poc) | `app/Models/Paciente.php`, `composer.json`, `config/scout.php` |
| `0494bd3` | 2023-05-16 | Thiago Fonseca | chore: meilisearch no compose | `.env.example`, `docker-compose.yml` |
| `8629f57` | 2023-05-18 | Marcos Teixeira | feat: indexa pacientes no meilisearch | `README.md`, `app/Http/Controllers/PacienteController.php` |
| `a9de541` | 2023-06-06 | Marcos Teixeira | Revert "feat: indexa pacientes no meilisearch" | `README.md`, `app/Http/Controllers/PacienteController.php` |
| `307e564` | 2023-06-06 | Marcos Teixeira | Revert "chore: meilisearch no compose" | `.env.example`, `docker-compose.yml` |
| `c99efbb` | 2023-06-06 | Marcos Teixeira | Revert "feat: busca de pacientes com scout (poc)" | `app/Models/Paciente.php`, `composer.json`, `config/scout.php` |

- **Rastros:** S2:65-81 (problema, proposta, avaliação e reversão em 2023-06-06).
- **Preliminar:** candidata. Status provável: Rejected.

### C22 — WhatsApp pela Cloud API como canal principal, com SMS de fallback e opt-in

- **O que mudou:** canal de WhatsApp pela Cloud API da Meta, com aceite pelo paciente e cadeia que cai para o SMS.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `174d1ba` | 2023-09-05 | Marcos Teixeira | feat: canal de whatsapp pela cloud api | `app/Lembretes/Canais/WhatsAppCloud.php`, `config/lembretes.php` |
| `e1dc55f` | 2023-09-06 | Beatriz Nogueira | feat: opt-in de whatsapp no cadastro do paciente | `app/Http/Controllers/PacienteController.php`, `app/Models/Paciente.php`, `database/migrations/2023_09_06_104000_add_aceita_whatsapp_to_pacientes_table.php` (+4 arquivos) |
| `16d93d2` | 2023-09-12 | Marcos Teixeira | feat: whatsapp como canal principal com fallback para sms | `.env.example`, `app/Lembretes/Canais/EmailCanal.php`, `app/Lembretes/Canais/LogCanal.php` (+9 arquivos) |
| `0e38e8f` | 2023-09-19 | Marcos Teixeira | test: fallback dos canais de lembrete | `tests/Feature/Lembretes/EnviarLembreteTest.php`, `tests/Unit/CanalComFallbackTest.php` |

- **Rastros:** S2:85-102 (anúncio, números do piloto, implementação, alternativas), S1:55 (previsão de 2020).
- **Preliminar:** candidata forte. Emenda a C09.

### C23 — Remoção do canal de e-mail

- **O que mudou:** a implementação de e-mail dos lembretes foi removida.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `5b4aca3` | 2023-12-05 | Juliana Prado | chore: remove canal de e-mail dos lembretes | `app/Lembretes/Canais/EmailCanal.php` |

- **Rastros:** nenhum direto.
- **Preliminar:** dúvida: consequência da C22 ou decisão própria.

### C24 — Serviço de disponibilidade compartilhado por painel e API

- **O que mudou:** a regra de disponibilidade da agenda saiu dos controladores para um serviço, usado também pela API.
- **Commits:**

| Commit | Data | Autor | Assunto | Arquivos (até 3) |
|---|---|---|---|---|
| `e3b2252` | 2025-01-21 | Camila Rocha | refactor: extrai disponibilidade da agenda para um serviço | `app/Agenda/Disponibilidade.php`, `app/Console/Commands/RelatorioFaltas.php`, `app/Http/Controllers/AgendaController.php` (+2 arquivos) |
| `a09664a` | 2025-01-23 | Camila Rocha | test: serviço de disponibilidade | `tests/Feature/Agenda/DisponibilidadeTest.php` |
| `8cd4f7d` | 2025-02-18 | Beatriz Nogueira | refactor(api): horários livres usam o serviço de disponibilidade | `app/Http/Controllers/Api/V1/AgendamentoController.php`, `app/Http/Controllers/Api/V1/HorarioController.php`, `tests/Feature/Api/AgendamentosTest.php` |

- **Rastros:** nenhum.
- **Preliminar:** dúvida (refactor sem registro).

### C25 — Deploy pela pipeline

- **O que mudou:** o deploy passou a ser feito por uma pipeline que atualiza o código nas instâncias, roda as migrations e reinicia o worker.
- **Commits:** nenhum exclusivo. O commit que remove o script da VPS, `cad4e26` (2021-06-08), está listado na C13.
- **Rastros:** P1:32, P1:58 ("a pipeline troca o código primeiro e migra depois").
- **Preliminar:** dúvida. Não há registro de quando, nem de por quê.

### C26 — PostgreSQL como banco de dados

- **O que mudou:** o banco escolhido no projeto inicial foi o PostgreSQL.
- **Commits:** nenhum exclusivo. O commit `c5c258b` (2019-04-01) está listado na C01.
- **Rastros:** A1:47, D1:23.
- **Preliminar:** dúvida. A escolha aparece numa linha, sem motivo.

## 2A. Linha do tempo provada (S002)

Acrescentado na sessão `P001-S002`, em 2026-12-08. Cada linha abaixo foi conferida por comando: existência no HEAD com `git cat-file -e HEAD:<caminho>`, adição e remoção com `git log --diff-filter=AD -- <caminho>`, e leitura das linhas alteradas dos commits citados. "Último commit de implementação" é o último commit que constrói o mecanismo; teste e correção posteriores entram em "Depois".

### C01 — Monolito Laravel com telas em Blade

- **Primeiro registro:** `c5c258b` (2019-04-01), um dia antes da ata (A1:34).
- **Implementação:** de `c5c258b` até `92b00f0` (2019-04-01), que removeu `package.json`, `webpack.mix.js`, `resources/js/app.js` e `resources/sass/app.scss`.
- **Depois:** upgrades de framework (`5f57d55`, `2069974`, `9cae2ef`, `40d1dc9`), sem mudança na decisão.
- **No HEAD (683762f):** `composer.json` com `laravel/framework` ^10.10 e `php` ^8.2; 8 arquivos de view em 7 pastas de `resources/views/`; nenhum arquivo de build de JavaScript.
- **Relações:** relates to C11 (a API mora no mesmo monólito, S1:82).

### C02 — Um schema PostgreSQL por clínica

- **Primeiro registro:** A1:57 (2019-04-02).
- **Implementação:** de `3b304c1` (2019-05-06) até `47031f4` (2019-05-17); `7a4da6a` criou `app/Http/Middleware/DefinirSchemaTenant.php` e a pasta `database/migrations/tenant`.
- **Depois:** melhorias no comando (`6d40f5d`, `827eee1`, `d2bbdab`), sendo `d2bbdab` (2022-04-20) o último commit de implementação.
- **Desfazimento:** a pasta `database/migrations/tenant` deixou de existir em `08fab1a` (2022-06-09); `827b1b7` (2022-06-28) removeu `app/Http/Middleware/DefinirSchemaTenant.php`, `app/Console/Commands/TenantsMigrate.php`, `app/Console/Commands/CriarTenant.php` e `app/Tenancy/GerenciadorSchemas.php`.
- **No HEAD:** nenhum desses arquivos.
- **Relações:** superseded by C19 (`827b1b7`; A2:53-55).

### C03 — Lembretes por e-mail de forma síncrona por comando agendado

- **Primeiro registro:** A1:50 (2019-04-02), também A1:25.
- **Implementação:** `2187466` (2019-06-04), que registrou `lembretes:enviar` a cada 10 minutos em `app/Console/Kernel.php`. É também o último commit de implementação.
- **Depois:** testes do comando em `136dc02` (2019-09-18).
- **Desfazimento:** `d79772d` (2020-02-17) removeu `app/Console/Commands/EnviarLembretes.php` e criou `app/Console/Commands/EnfileirarLembretes.php`.
- **No HEAD:** o comando antigo não existe.
- **Relações:** superseded by C08 (S1:19, S1:31).

### C04 — Login da equipe com sessão em arquivo

- **Primeiro registro:** `4cef92a` (2019-04-08); D1:59 (julho de 2019). O `.env.example` do primeiro commit trazia `SESSION_DRIVER=file`.
- **Implementação:** `4cef92a`, também o último commit de implementação.
- **Mudança:** `4e96d46` (2021-08-17) trocou o padrão de sessão para Redis.
- **No HEAD:** `app/Http/Controllers/Auth/LoginController.php`; `config/session.php` com `'driver' => env('SESSION_DRIVER', 'redis')`; `routes/web.php` com grupo `['auth', 'tenant']`.
- **Relações:** a sessão em arquivo foi substituída por C17 (S1:118, S1:122; `4e96d46`).

### C05 — Anexos no disco local

- **Primeiro registro:** `33e9bfb` (2019-06-07); D1:55 (julho de 2019).
- **Implementação:** `33e9bfb`, também o último commit de implementação.
- **Desfazimento:** `1eec607` (2021-08-11) criou `app/Anexos/ArmazenamentoAnexos.php` para o S3; o disco local de anexos saiu de `config/filesystems.php` em `d7a7363` (2022-08-09).
- **No HEAD:** `config/filesystems.php` sem disco local de anexos.
- **Relações:** superseded by C16 (S1:121).

### C06 — VPS única com deploy por script

- **Primeiro registro:** A1:48 (2019-04-02); D1:63 e D1:65 (julho de 2019).
- **Implementação:** `48fa4b5` (2019-06-25), que criou `scripts/deploy.sh` e `scripts/crontab`. É também o último commit de implementação.
- **Desfazimento:** `cad4e26` (2021-06-08) removeu os dois arquivos; S1:105 registra a VPS desligada em junho de 2021.
- **No HEAD:** sem pasta `scripts/`.
- **Relações:** superseded by C13 (hospedagem: S1:105; `cad4e26`). A forma de deploy foi substituída pela pipeline (C25: P1:32).

### C07 — Sentry

- **Primeiro registro:** `2bc64ae` (2019-09-10), que acrescentou `sentry/sentry-laravel` ao `composer.json` e `SENTRY_LARAVEL_DSN` ao `.env.example`.
- **Implementação:** `2bc64ae`, também o último commit de implementação.
- **Depois:** atualização da dependência em `4e03756` (2024-09-24).
- **No HEAD:** `config/sentry.php`, `app/Exceptions/Handler.php`, `sentry/sentry-laravel` ^4.1 no `composer.json`.

### C08 — Fila no Redis com worker dedicado

- **Primeiro registro:** S1:12 (2020-02-11, o problema); a decisão está em S1:29-32 (2020-02-12).
- **Implementação:** de `e4cf1d5` (2020-02-12) até `8142e75` (2020-02-27). `e4cf1d5` criou no `docker-compose.yml` o serviço `worker` (`php artisan queue:work redis --queue=notificacoes,default`) e o serviço `redis`.
- **Depois:** `83763e2` (2024-03-12) ajustou parâmetros do job (categoria N11).
- **No HEAD:** `docker-compose.yml` com `worker` e `redis`; `app/Jobs/EnviarLembreteAgendamento.php`; `app/Console/Commands/EnfileirarLembretes.php`; `config/queue.php` com padrão Redis; `app/Console/Kernel.php` com `lembretes:enfileirar` a cada 10 minutos e `withoutOverlapping`.
- **Relações:** supersedes C03 (`d79772d`; S1:19, S1:31); relates to C10 e C22 (o job recebe o canal por `CanalLembrete`).

### C09 — SMS pelo Twilio em canal único

- **Primeiro registro:** S1:46-47 (2020-03-10, o problema); a decisão em S1:53-59 (mesmo dia).
- **Implementação:** de `850b301` (2020-03-10, commit compartilhado com C10) até `ecca671` (2020-03-16), que trocou o canal padrão de `email` para `sms` em `config/lembretes.php` e criou a variável `LEMBRETES_CANAL`.
- **Depois:** testes em `4c4d6a8` (2020-05-06) e correção em `13eb367` (2020-09-09).
- **Mudança:** `16d93d2` (2023-09-12) trocou `canal` por `canais` com `['whatsapp', 'sms']`.
- **No HEAD:** `app/Lembretes/Canais/SmsTwilio.php`; `config/lembretes.php` com `'canais' => ['whatsapp', 'sms']`.
- **Relações:** amended by C22 (`16d93d2`; S2:85-86, S2:93-94); relates to C10 (S1:56-60).

### C10 — Interface `CanalLembrete`

- **Primeiro registro:** S1:56-57 (2020-03-10).
- **Implementação:** `850b301` (2020-03-10) criou `app/Lembretes/CanalLembrete.php` e `app/Lembretes/Canais/EmailCanal.php`; `8e6ba6a` (2020-07-08) acrescentou `app/Lembretes/Canais/LogCanal.php`.
- **No HEAD:** `app/Lembretes/CanalLembrete.php`, `app/Lembretes/FabricaDeCanais.php` e `app/Lembretes/CanalComFallback.php`.
- **Relações:** relates to C09 (S1:56-60); relates to C22 (S2:90-91).

### C11 — API REST versionada na URL

- **Primeiro registro:** S1:80-87 (2021-02-17).
- **Implementação:** de `c1f87bc` (2021-03-09) até `b267361` (2021-03-17), em `routes/api.php`.
- **Depois:** testes em `4f09b9c` (2021-03-23); entrada em produção em S1:100 (2021-03-24); funcionalidades e correções posteriores na API (N1 e N2).
- **No HEAD:** `routes/api.php` com `Route::prefix('v1')`, rota `/auth/token` e grupo `['auth:sanctum', 'tenant']`; controladores em `app/Http/Controllers/Api/V1/`.
- **Relações:** relates to C12 (S1:93); relates to C01 (S1:82).

### C12 — Token opaco do Sanctum em vez de JWT

- **Primeiro registro:** S1:88-93 (2021-02-17); S1:94-95 (2021-02-18).
- **Implementação:** `4381c6b` (2021-03-02) e `e75f608` (2021-03-04). `e75f608` fez `app/Http/Middleware/DefinirSchemaTenant.php` ler o cabeçalho `X-Clinica` quando não há usuário logado.
- **Mudança:** `827b1b7` (2022-06-28) criou `app/Http/Middleware/IdentificarTenantPorCabecalho.php`; `9356b12` (2022-07-12) removeu esse arquivo e passou a identificar o tenant pelo dono do token.
- **No HEAD:** `config/sanctum.php`; `app/Http/Controllers/Api/V1/AuthController.php`, que recebe o slug da clínica no login e chama `createToken`; `app/Models/Paciente.php` com `HasApiTokens`.
- **Relações:** relates to C11 (S1:93); relates to C19 (`9356b12`).

### C13 — Migração da VPS para a AWS

- **Primeiro registro:** `69b2887` (2021-05-11), que pôs `$proxies = '*'` em `app/Http/Middleware/TrustProxies.php` e `LOG_CHANNEL=stderr` no `.env.example`; o anúncio está em S1:105 (2021-06-07).
- **Implementação no repo:** de `69b2887` até `cad4e26` (2021-06-08).
- **No HEAD:** a infraestrutura de produção não está no repositório. Ficam o `.env.example` com as variáveis `AWS_*` e o `docker-compose.yml`, que é só de desenvolvimento. Nenhum arquivo de pipeline ou de infraestrutura de produção.
- **Relações:** supersedes C06 (S1:105; `cad4e26`).

### C14 — Scheduler em contêiner próprio

- **Primeiro registro:** `d93c79b` (2021-06-15).
- **Implementação:** `d93c79b`, também o último commit. Acrescentou no `docker-compose.yml` o serviço `scheduler`, com `php artisan schedule:work`.
- **No HEAD:** `docker-compose.yml` com o serviço `scheduler`.
- **Observação:** o commit muda só o compose de desenvolvimento; nenhum registro trata da produção.

### C15 — Duas instâncias atrás do balanceador

- **Primeiro registro:** `69b2887` (2021-05-11), aplicação preparada para rodar atrás do balanceador. A segunda instância aparece em S1:113, subida em 2021-08-09.
- **Último registro:** S1:131 (2021-08-18), duas instâncias de volta.
- **Commits:** nenhum exclusivo.
- **No HEAD:** nenhum arquivo descreve as instâncias.
- **Relações:** é o gatilho de C16 e de C17 (S1:114-122).

### C16 — Anexos no S3 com URL temporária

- **Primeiro registro:** S1:114-116 (2021-08-10, o problema); a decisão em S1:121 (mesmo dia).
- **Implementação:** de `72295a3` (2021-08-10) até `220dd2e` (2021-08-12).
- **Depois:** correção em `6ac7756` (2021-08-24) e testes em `e1f518b` (2021-09-14); `d7a7363` (2022-08-09) removeu `app/Console/Commands/MigrarAnexosParaS3.php`.
- **No HEAD:** `app/Anexos/ArmazenamentoAnexos.php` com `DISCO = 's3'` e `temporaryUrl`; `config/filesystems.php` com disco `s3`; `league/flysystem-aws-s3-v3` no `composer.json`; serviço `s3` no `docker-compose.yml`.
- **Relações:** supersedes C05 (S1:121; `1eec607`).

### C17 — Sessões no Redis

- **Primeiro registro:** S1:117-118 (2021-08-10, o problema); a decisão em S1:122 (mesmo dia).
- **Implementação:** `4e96d46` (2021-08-17), também o último commit. Trocou os padrões de `config/session.php` e `config/cache.php` para Redis.
- **No HEAD:** `config/session.php` com `'driver' => env('SESSION_DRIVER', 'redis')`.
- **Relações:** substitui a sessão em arquivo de C04 (S1:118, S1:122; `4e96d46`).

### C18 — Criptografia de campos e hash de CPF

- **Primeiro registro:** E1:16-26 (2022-05-03); adesão de Rafael em E1:52 (2022-05-04).
- **Implementação:** de `1be1d22` (2022-05-10) até `1896d92` (2022-05-17).
- **Depois:** testes em `0b019de` (2022-05-24). A2:72 registra os casts em produção desde 2022-05-17.
- **No HEAD:** `app/Criptografia/HashCpf.php`; `app/Models/Paciente.php` com `'cpf' => 'encrypted'` e `cpf_hash`; `app/Models/Agendamento.php` com `'notas_clinicas' => 'encrypted'`; `app/Console/Commands/CriptografarDadosPacientes.php`; `CPF_HASH_KEY` no `.env.example`.
- **Relações:** C19 depends on this (A2:66-72; E1:25-26).

### C19 — Schema único com `tenant_id`

- **Primeiro registro:** P1:80 (2022-04-14, ação do postmortem). A consulta à DPO está em E1:14 (2022-05-03) e a decisão em A2:55 (2022-05-20).
- **Implementação:** de `396964c` (2022-06-07) até `d7a7363` (2022-08-09), que removeu `app/Console/Commands/UnificarSchemas.php`.
- **Migração em produção:** S1:147 (2022-06-27).
- **Depois:** correção de fuso em `81c9949` (2022-11-08; S2:25-33) e teste do middleware em `e5cb391` (2024-09-10).
- **No HEAD:** `app/Tenancy/BelongsToTenant.php`, `app/Tenancy/TenantContext.php`, `app/Tenancy/TenantScope.php`, `app/Http/Middleware/IdentificarTenant.php` e `database/migrations/2022_06_09_162000_add_tenant_id_to_tabelas_da_clinica.php`.
- **Relações:** supersedes C02 (`827b1b7`; A2:53-55); depends on C18 (A2:66-72; E1:25-26); relates to C12 (`9356b12`).
- **Divergência a registrar:** A2:62 contra S2:103-105 (motivo). Decisão da S003.

### C20 — Evento de mudança de status e listeners

- **Primeiro registro:** `8aad4ed` (2022-10-04).
- **Implementação:** até `9c5c3ab` (2022-10-06).
- **Depois:** `3f24942` (2023-11-14) usou o evento para avisar a lista de espera e criou `app/Listeners/AvisarListaEspera.php`.
- **No HEAD:** `app/Events/AgendamentoStatusAlterado.php`, `app/Listeners/RegistrarMudancaDeStatus.php` e `app/Listeners/AvisarListaEspera.php`.

### C21 — Busca com Laravel Scout e Meilisearch

- **Primeiro registro:** S2:65-72 (2023-05-09).
- **Implementação:** `a08461f` (2023-05-16), `0494bd3` (2023-05-16, serviço `meilisearch` no `docker-compose.yml`) e `8629f57` (2023-05-18). Em uso desde S2:73 (2023-05-18).
- **Problema:** S2:74-75 (2023-05-24).
- **Reversão:** `a9de541`, `307e564` e `c99efbb` (2023-06-06); S2:76-81.
- **No HEAD:** sem `config/scout.php`, sem Meilisearch no `docker-compose.yml`, sem Scout no `composer.json`.

### C22 — WhatsApp pela Cloud API com SMS de fallback

- **Primeiro registro:** `174d1ba` (2023-09-05). O piloto de julho e agosto é citado em S2:87, sem commits próprios.
- **Implementação:** até `16d93d2` (2023-09-12), que criou `app/Lembretes/CanalComFallback.php` e `app/Lembretes/FabricaDeCanais.php`.
- **Depois:** testes em `0e38e8f` (2023-09-19); `5b4aca3` (2023-12-05) removeu o canal de e-mail (C23).
- **No HEAD:** `app/Lembretes/Canais/WhatsAppCloud.php`, `app/Lembretes/CanalComFallback.php`, `app/Lembretes/FabricaDeCanais.php`; `config/lembretes.php` com `'canais' => ['whatsapp', 'sms']`; `aceita_whatsapp` em `app/Models/Paciente.php`.
- **Relações:** amends C09 (`16d93d2`; S2:85-86, S2:93-94); relates to C10 (S2:90-91).

### C23 — Remoção do canal de e-mail

- **Primeiro registro:** `5b4aca3` (2023-12-05), único commit. Removeu `app/Lembretes/Canais/EmailCanal.php`.
- **No HEAD:** sem o arquivo.
- **Relação com C22:** nenhuma fonte liga as duas.

### C24 — Serviço de disponibilidade

- **Primeiro registro:** `e3b2252` (2025-01-21).
- **Implementação:** até `8cd4f7d` (2025-02-18).
- **No HEAD:** `app/Agenda/Disponibilidade.php`.

### C25 — Deploy pela pipeline

- **Primeiro registro:** `cad4e26` (2021-06-08), por inferência: o script de deploy foi removido sem substituto no repositório. Primeira menção explícita: P1:32 (2022-04-14).
- **No HEAD:** nenhum arquivo de pipeline.
- **Relações:** substitui a forma de deploy de C06 (`cad4e26`; P1:32).

### C26 — PostgreSQL como banco

- **Primeiro registro:** `c5c258b` (2019-04-01), cujo `.env.example` já trazia `DB_CONNECTION=pgsql`; A1:47 (2019-04-02).
- **Implementação:** `c5c258b`, também o último commit.
- **Depois:** versões do Postgres no compose (`ea99585`, `3962b4f`, `c83bd4a`), categoria N8.
- **No HEAD:** `config/database.php` com `'default' => env('DB_CONNECTION', 'pgsql')`; serviço `postgres` no `docker-compose.yml`.

### Relações provadas (resumo)

| De | Relação | Para | Evidência do primeiro lado | Evidência do outro lado |
|---|---|---|---|---|
| C19 | substitui | C02 | `827b1b7`; A2:53-55 | arquivos do schema por clínica fora do HEAD |
| C08 | substitui | C03 | `d79772d`; S1:19, S1:31 | `app/Console/Commands/EnviarLembretes.php` fora do HEAD |
| C16 | substitui | C05 | `1eec607`; S1:121 | `config/filesystems.php` sem disco local de anexos |
| C13 | substitui | C06 | `cad4e26`; S1:105 | `scripts/deploy.sh` fora do HEAD |
| C17 | substitui a sessão de | C04 | `4e96d46`; S1:118, S1:122 | `config/session.php` com padrão Redis |
| C22 | emenda | C09 | `16d93d2`; S2:85-86, S2:93-94 | `config/lembretes.php` com `canais` em vez de `canal` |
| C19 | depende de | C18 | A2:66-72; E1:25-26 | commits de C18 (2022-05) antes dos de C19 (2022-06) |
| C10 | relaciona-se com | C09 e C22 | S1:56-60; S2:90-91 | `app/Lembretes/CanalLembrete.php` no HEAD |
| C12 | relaciona-se com | C11 e C19 | S1:93; `9356b12` | `routes/api.php` com `auth:sanctum` |
| C11 | relaciona-se com | C01 | S1:82 | API em `routes/api.php`, no mesmo repositório |
| C15 | dispara | C16 e C17 | S1:114-122 | commits de 2021-08-10 em diante |

## 2B. Porquê, Needs Input e veredito pela regra dos 3 Es (S003)

Acrescentado na sessão `P001-S003`, em 2026-12-08. Cada citação está no formato `SIGLA:linha — "texto literal"` e foi conferida por comando por `plans/tools/checar_evidencias.py`.

**Regra dos 3 Es, como foi aplicada.** Uma decisão pede ADR quando as três condições valem:

- **Estrutural:** molda a estrutura do sistema (componentes, dados, integrações, implantação).
- **Evidente:** há registro de que foi uma decisão (discussão, "decidido" ou item de stack em ata ou documento), e não só um commit ou um padrão do framework.
- **Estável:** vigorou por tempo relevante ou segue vigente. Experimento de semanas não conta.

### C01 — Monolito Laravel com telas em Blade

- **Veredito:** ADR-001, Accepted.
- **Motivo registrado:** A1:38 — "o time (Rafael e Juliana) domina PHP e Laravel e já entregou projetos assim;"; A1:39 — "com três meses de prazo, não há espaço para aprender stack nova nem para manter dois projetos (API + front);"; A1:40 — "as telas do MVP são formulários e listagens, sem necessidade de interface muito dinâmica."
- **Alternativas:** A1:42 — "back-end em Node com uma SPA em React."; descartada em A1:43 — "porque ninguém do time tem experiência real com essa combinação e o prazo do MVP não comporta a curva de aprendizado."
- **Consequências registradas:** positiva, as do motivo (A1:38-40). Negativa prevista: A1:43 — "pode fazer sentido rever no futuro se houver app ou front mais rico, mas não agora."
- **Needs Input:** consequências observadas depois de 2019 não estão registradas em nenhuma fonte.
- **Data e relações:** 2019-04-01 (commits `c5c258b` e `92b00f0`, anteriores à ata). Relates to ADR-008.

### C02 — Um schema PostgreSQL por clínica

- **Veredito:** ADR-002, Superseded por ADR-014.
- **Motivo registrado:** A1:55 — "ele recomendou que os dados de cada clínica fiquem isolados uns dos outros da forma mais forte que for viável, para que um erro de programação não exponha pacientes de uma clínica para outra."; D1:28 — "O isolamento por schema existe por causa da LGPD."; D1:28 — "Essa foi a orientação do advogado da empresa."
- **Decisão:** A1:57 — "isolamento por **um schema por clínica** no banco".
- **Alternativas:** A1:59 — "banco único com uma coluna `clinica_id` em cada tabela, filtrando por ela nas consultas."; A1:60 — "pelo risco de vazamento de dados entre clínicas: basta uma consulta sem o filtro para mostrar dados de outra clínica."
- **Consequências registradas:** positiva: A1:60 — "Com schemas separados, uma consulta esquecida não enxerga outra clínica."; negativa, registrada depois: P1:57 — "O tempo total é a soma do tempo de cada schema, e cresce com o número de clínicas."; A2:17 — "durante o deploy existe um estado misto".
- **Needs Input:** não há registro, de 2019, de avaliação do custo do modelo (migrations por schema, criação de clínica).
- **Data e relações:** 2019-04-02 (A1:57). Superseded by ADR-014 (`827b1b7`).

### C03 — Lembretes por e-mail de forma síncrona por comando agendado

- **Veredito:** ADR-003, Superseded por ADR-005.
- **Decisão registrada:** A1:50 — "Lembretes: comando agendado no cron (detalhes com a Juliana)."; A1:25 — "lembrete do atendimento para o paciente por e-mail;"
- **Desenho:** D1:51 — "envia o e-mail na hora (de forma síncrona, pelo SMTP configurado no `.env`) e grava `lembrete_enviado_em`."
- **Motivo registrado:** S1:8 — "por enquanto síncrono mesmo, são 3 clínicas" (dito em 2019-06-03, na entrega; é o único registro).
- **Alternativas:** Needs Input. Nenhuma fonte registra alternativas de 2019 para o envio dos lembretes.
- **Consequências registradas:** negativa: S1:13 — "o `lembretes:enviar` ontem às 18h levou 14 min pra rodar"; S1:14 — "como o cron chama a cada 10 min, a próxima execução começa antes da anterior acabar e as duas pegam os mesmos agendamentos"
- **Data e relações:** 2019-04-02 (A1:50). Superseded by ADR-005 (`d79772d`).

### C04 — Login da equipe com sessão em arquivo

- **Veredito:** não pede ADR. Estrutural: sim (onde fica a sessão). Evidente: não. D1:59 — "A sessão é a padrão do Laravel, em arquivo" é um padrão do framework, e o `.env.example` do primeiro commit já trazia `SESSION_DRIVER=file`. Estável: sim, até 2021.
- **Destino:** contexto da ADR-012.

### C05 — Anexos no disco local

- **Veredito:** não pede ADR. Estrutural: sim. Evidente: não: só a descrição de D1:55 — "Exames e documentos enviados pela recepção ficam no disco local do servidor", sem registro de decisão; é o disco padrão do framework. Estável: sim, de 2019 a 2021.
- **Destino:** contexto da ADR-011.

### C06 — Implantação numa VPS única

- **Veredito:** ADR-004, Superseded por ADR-010.
- **Decisão registrada:** A1:48 — "Hospedagem: uma VPS contratada pelo Rafael; ele cuida do servidor e dos backups."
- **Desenho:** D1:63 — "Produção roda numa única VPS: nginx, PHP-FPM, PostgreSQL e o cron no mesmo servidor, com backup diário do banco feito pelo provedor."; D1:65 — "O deploy é feito com `scripts/deploy.sh`."
- **Motivo:** Needs Input. Nenhuma fonte diz por que uma VPS única.
- **Alternativas:** Needs Input.
- **Consequências registradas:** negativa, registrada depois: S1:25 — "isso pesaria no Postgres, que já fica apertado na VPS de tarde"; S1:68 — "o disco da VPS tá em 85%"
- **Nota:** o script de deploy foi removido em `cad4e26` e o deploy passou a ser feito por pipeline (P1:32 — "O deploy é feito pela pipeline"), sem registro de quando nem de por quê.
- **Data e relações:** 2019-04-02 (A1:48). Superseded by ADR-010 (`cad4e26`; S1:105).

### C07 — Sentry

- **Veredito:** não pede ADR. Estrutural: em parte (observabilidade é transversal). Evidente: não: só o commit `2bc64ae`; nenhuma fonte registra a decisão. Estável: sim.

### C08 — Fila no Redis com worker dedicado

- **Veredito:** ADR-005, Accepted. Supersedes ADR-003. Relates to ADR-007.
- **Problema registrado:** S1:12 — "reclamando que paciente recebeu o lembrete duas vezes, às vezes três"; S1:16 — "o envio é síncrono, uma conexão smtp por e-mail, e o smtp da VPS fica lento de tarde"
- **Alternativas:** S1:24 — "database é o mais fácil, não precisa subir nada novo, só a tabela jobs"; S1:25 — "database eu não queria. o worker fica fazendo polling e lock na tabela jobs o tempo todo, isso pesaria no Postgres, que já fica apertado na VPS de tarde"; S1:27 — "sqs seria legal mas a gente nem tá na aws"; S1:28 — "não vou abrir conta na aws só pra ter fila. se um dia a gente for pra lá a gente revê"
- **Decisão:** S1:29 — "então redis. sobe um container de redis na VPS e roda o worker num container separado"; S1:31 — "fechado: redis + worker dedicado. o comando vira `lembretes:enfileirar`, só seleciona o que tem que sair e despacha um job por lembrete"; S1:32 — "na fila `notificacoes`. separa da default pq vai ter outras coisas lá"; S1:34 — "precisa de uma trava pra não despachar o mesmo lembrete duas vezes se o worker atrasar"
- **Consequências registradas:** positivas: S1:43 — "o enfileirar tá rodando em 3 segundos agora"; S1:44 — "nenhuma reclamação de duplicado desde ontem"; P1:68 — "Os jobs de lembrete ficaram no Redis e puderam ser reprocessados."; negativa: P1:21 — "jobs da fila `notificacoes` falharam para clínicas não migradas."
- **Needs Input:** nenhum para motivo, alternativas e consequências.
- **Data e relações:** 2020-02-12 (S1:29-32; commit `e4cf1d5`).

### C09 — SMS pelo Twilio em canal único

- **Veredito:** ADR-006, Accepted. Amended by ADR-016. Relates to ADR-007.
- **Problema registrado:** S1:46 — "paciente não lê e-mail"; S1:47 — "faltas subiram pra 22% em fevereiro"
- **Alternativa:** S1:51 — "não dá pra continuar só no e-mail e melhorar o texto/horário? tipo mandar 24h antes e de novo 2h antes"; S1:52 — "acho que não resolve. o paciente não abre o e-mail, não é questão de horário"
- **Decisão:** S1:53 — "ficar só no e-mail não resolve as faltas. vamos de SMS"; S1:54 — "provedor externo, não vou inventar nada. olhei o Twilio, API simples e tem número brasileiro"; S1:59 — "por enquanto simples: um canal pra todo mundo, configurado no .env"
- **Consequências registradas:** positiva: S1:65 — "SMS em produção nas 3 parceiras primeiro."; negativas: S1:162 — "o provedor de SMS ficou instável (Twilio estourando timeout direto) e vi job de lembrete preso e alguns repetidos"; S2:94 — "é caro por mensagem e paciente lê muito menos que whatsapp"
- **Needs Input:** não há registro de medição de faltas depois do SMS, só do piloto de WhatsApp.
- **Data e relações:** 2020-03-10 (S1:53-54).

### C10 — Interface `CanalLembrete`

- **Veredito:** ADR-007, Accepted. Relates to ADR-005, ADR-006, ADR-015 e ADR-016.
- **Motivo registrado:** S1:55 — "um dia vai ter WhatsApp, deixa preparado"; S1:56 — "o job não chama o Twilio direto."; S1:57 — "quando vier whatsapp é só mais uma"
- **Alternativas:** Needs Input.
- **Consequências registradas:** positiva: S2:90 — "quase não mexemos no job"; S2:91 — "a interface de 2020 se pagou". Negativa: Needs Input.
- **Data e relações:** 2020-03-10 (S1:56-57; commit `850b301`).

### C11 — API REST versionada na URL

- **Veredito:** ADR-008, Accepted. Relates to ADR-001 e ADR-009.
- **Contexto:** S1:82 — "a api mora no mesmo monolito, em routes/api.php"; o plano de 2019 previa outra coisa: D1:69 — "App do paciente em React Native, consumindo uma API GraphQL."
- **Motivo registrado:** S1:83 — "app de loja não dá pra forçar atualização, tem paciente que vai ficar meses com a versão velha instalada"; S1:84 — "então a gente não pode quebrar contrato."
- **Alternativa:** S1:85 — "versão no header não seria mais"; S1:86 — "até seria, mas na URL é mais fácil de enxergar no log e de rotear."
- **Consequências registradas:** positiva: S1:157 — "o app 3.0 continua usando /api/v1, não precisou de v2". Negativa: Needs Input.
- **Needs Input:** a comparação entre REST e GraphQL não está registrada em nenhuma fonte.
- **Data e relações:** 2021-02-17 (S1:83-87).

### C12 — Token opaco do Sanctum em vez de JWT

- **Veredito:** ADR-009, Accepted. Relates to ADR-008 e ADR-014.
- **Alternativa:** S1:88 — "pensei em JWT com tymon/jwt-auth, que eu usava no meu emprego anterior"; S1:90 — "blacklist no cache, ou token curto com refresh"
- **Motivo registrado:** S1:89 — "jwt stateless é chato de revogar."; S1:91 — "o Sanctum resolve: token opaco guardado no banco, revogar é apagar a linha"; S1:92 — "e é oficial do laravel, menos uma dependência de terceiro. topo Sanctum"
- **Decisão:** S1:93 — "fechado: REST, /api/v1, Sanctum com um token por dispositivo"
- **Consequências registradas:** positiva: a revogação (S1:91). Dificuldade registrada: S1:94 — "o paciente loga antes de a gente saber a clínica", contornada em S1:95 e mudada em `9356b12`.
- **Needs Input:** consequências negativas posteriores não estão registradas em fonte.
- **Data e relações:** 2021-02-17 (S1:91-93).

### C13 — Migração da VPS para a AWS

- **Veredito:** ADR-010, Accepted. Supersedes ADR-004.
- **Registro:** S1:105 — "a migração da VPS pra AWS terminou na sexta. RDS, ElastiCache, aplicação e worker rodando lá. a VPS desliga dia 30"; commits `69b2887` (2021-05-11, aplicação atrás do balanceador) e `cad4e26` (2021-06-08, remoção do script de deploy).
- **Estado em 2022:** P1:27 — "Postgres gerenciado na AWS (RDS), uma instância"; P1:28 — "Duas instâncias da aplicação Laravel atrás de um balanceador."; P1:30 — "Redis gerenciado (ElastiCache) para fila e sessões."
- **Motivo:** Needs Input. **Alternativas:** Needs Input. **Data exata da decisão:** Needs Input (a migração terminou na sexta anterior a 2021-06-07; o primeiro registro é o commit de 2021-05-11).
- **Consequências registradas:** só como contexto: E1:20 — "o banco na AWS já está com criptografia de disco ativada"
- **Data e relações:** 2021-06-07 (S1:105).

### C14 — Scheduler em contêiner próprio

- **Veredito:** não pede ADR. Evidente: não: só o commit `d93c79b`, no compose de desenvolvimento; nenhuma fonte registra a decisão nem a produção.

### C15 — Duas instâncias atrás do balanceador

- **Veredito:** não pede ADR. Estrutural: sim. Evidente: não: S1:113 — "subi ontem no fim do dia a segunda instância da aplicação atrás do balanceador" é relato de uma ação, sem registro de decisão nem de motivo. Estável: sim.
- **Destino:** contexto das ADRs 011 e 012.

### C16 — Anexos no S3 com URL temporária

- **Veredito:** ADR-011, Accepted. Relates to ADR-012.
- **Problema registrado:** S1:114 — "o exame que a recepção subiu de manhã dá 404 quando abre"; S1:116 — "upload caiu numa instância e o download na outra"
- **Decisão:** S1:121 — "anexos vão pro S3. download por URL pré-assinada (`temporaryUrl`), expirando em poucos minutos. o arquivo nunca fica público"; S1:123 — "bucket com bloqueio de acesso público e criptografia, e uma role pra aplicação só com put/get nele"
- **Motivo:** o problema de S1:114-116. **Alternativas:** Needs Input.
- **Consequências registradas:** positiva: S1:132 — "testei upload e download alternando instância, tudo ok". Negativa: Needs Input.
- **Data e relações:** 2021-08-10 (S1:121; commit `72295a3`).

### C17 — Sessões no Redis

- **Veredito:** ADR-012, Accepted. Relates to ADR-011.
- **Problema registrado:** S1:117 — "gente sendo deslogada do nada"; S1:118 — "trocou de instância, perdeu a sessão"
- **Decisão:** S1:122 — "e no mesmo movimento a sessão vai pro Redis, que a gente já tem no ElastiCache"; S1:126 — "sessão é só SESSION_DRIVER=redis, usa a conexão que já existe"
- **Alternativas:** Needs Input. **Consequência negativa:** Needs Input.
- **Data e relações:** 2021-08-10 (S1:122; commit `4e96d46` de 2021-08-17).

### C18 — Criptografia de campos e hash de CPF

- **Veredito:** ADR-013, Accepted. A ADR-014 depende dela.
- **Origem:** E1:16 — "Notas clínicas e CPF precisam de criptografia em nível de campo."; E1:17 — "devem ser gravados já criptografados pela aplicação, campo a campo"
- **Motivo registrado:** E1:20 — "Com tudo numa base só, é exatamente esse cenário que precisamos reduzir."
- **Alternativa descartada:** E1:19 — "A criptografia em repouso do banco gerenciado não basta."
- **Busca por CPF:** E1:23 — "um valor calculado a partir do número com uma chave secreta (um hash com chave), que sempre dá o mesmo resultado para o mesmo CPF mas não permite voltar ao número"
- **Adesão:** E1:52 — "Vamos fazer a criptografia de CPF e notas clínicas antes de qualquer unificação, com o hash para a busca por CPF do jeito que você descreveu."
- **Condição de ordem:** E1:26 — "Não recomendo fazer as duas coisas ao mesmo tempo"
- **Consequências registradas:** o desenho adotado em A2:68-69. Negativas: Needs Input.
- **Nota:** E1:26 é uma condição de ordem, não uma alternativa. O passe do SubQ a listou como alternativa; corrigido aqui.
- **Data e relações:** 2022-05-04 (E1:52; orientação da DPO em 2022-05-03).

### C19 — Schema único com `tenant_id` e escopo global

- **Veredito:** ADR-014, Accepted. Supersedes ADR-002. Depends on ADR-013. Relates to ADR-009.
- **Gatilho:** P1:57 — "O tempo total é a soma do tempo de cada schema, e cresce com o número de clínicas."
- **Problemas a resolver:** A2:16 — "o tempo de migration cresce com o número de clínicas"; A2:17 — "durante o deploy existe um estado misto"
- **Alternativas:** A2:23 — "Manter um schema por clínica, rodando as migrations em paralelo por schema", descartada em A2:27 — "Só reduz o tempo; não muda a natureza do problema."; A2:29 — "Um banco por clínica", descartada em A2:33 — "Piora o problema de migração"; A2:35 — "Schema único com Row Level Security (RLS) do Postgres", descartada em A2:41 — "conflita com o pool de conexões" e A2:42 — "ninguém do time domina RLS."
- **Decisão:** A2:55 — "A migration passa a rodar uma vez só, independentemente do número de clínicas, e o deploy deixa de ter estado misto"
- **Condição:** A2:66 — "A unificação só começa depois que estiver em produção a criptografia de campos pedida pela DPO"
- **Consequências registradas:** positivas: S1:147 — "janela de sábado concluída, contagens batendo em todas as tabelas"; A2:62 — "Efeito colateral bem-vindo, citado pelo Thiago". Negativas: A2:59 — "pode trazer dados de outra clínica"; A2:60 — "a separação física deixa de existir"; bug de fuso vindo da reescrita do comando (S2:32 — "isso veio na reescrita do comando na unificação, em junho?"; S2:33 — "veio."), corrigido em `81c9949`.
- **Divergência de motivo:** A2:62 — "**Não foi motivo da escolha**; Rafael pediu para não vender a mudança internamente como economia, porque o motivo é o deploy." contra S2:103 — "a unificação do banco foi pra economizar no RDS" e S2:104 — "sim, a conta caiu bastante depois disso".
- **Fonte adotada: a ata.** Por quê: (1) é contemporânea da decisão (2022-05-20, redigida por Marcos na reunião) e registra a frase de quem propôs a opção; (2) no Slack, a frase é uma pergunta induzida de quem não participou da reunião (A2:7 lista os presentes), feita para um slide de conselho, e a resposta confirma que a conta caiu, não que a economia foi o motivo; (3) o `contexto/LEIA-ME.md` avisa que as pessoas falam de memória. A economia fica registrada como efeito colateral, não como motivo.
- **Consulta ao Jev (consultiva):** supported, confiança 0,99, sobre os trechos de A2:12-19, A2:55, A2:57-62 e S2:103-105.
- **Data e relações:** 2022-05-20 (A2:55).

### C20 — Evento de mudança de status e listeners

- **Veredito:** não pede ADR. Evidente: não: só os commits `8aad4ed` e `9c5c3ab`; nenhuma fonte registra a decisão nem o motivo.

### C21 — Busca com Laravel Scout e Meilisearch

- **Veredito:** não pede ADR. Estrutural: sim (serviço novo). Evidente: sim. Estável: não: S2:71 — "ok, mas é teste. duas semanas e a gente decide"; revertido em 2023-06-06 (`a9de541`, `307e564`, `c99efbb`), sem mudança na arquitetura.
- **Registro para a lista de descartados:** problema S2:65 — "se a recepção digita o nome com erro ou sem acento não acha"; resultado S2:76 — "resultado do teste da busca: não compensou"; motivos S2:77 — "é mais um serviço pra manter (índice, reindexação quando falha, backup, alerta), e pro volume atual a diferença foi pequena".

### C22 — WhatsApp pela Cloud API como canal principal, com SMS de fallback

- **Veredito:** duas ADRs, por serem duas decisões em datas diferentes: ADR-015 (canal WhatsApp pela Cloud API, sem BSP) e ADR-016 (WhatsApp como canal principal, com SMS de fallback).
- **Canal pela Cloud API (ADR-015):** S2:97 — "a Cloud API direta ficou simples: template aprovado no gerenciador da Meta e uma chamada HTTP por lembrete"; alternativa S2:95 — "por que direto na Cloud API da Meta e não num BSP?"; motivo S2:96 — "cobram por mensagem em cima do que a meta já cobra, e seria mais um intermediário guardando dado de paciente". Consequência negativa: Needs Input. Data: 2023-09-05 (commit `174d1ba`; a justificativa foi registrada em 2023-09-12). Relates to ADR-007 e ADR-016.
- **Canal principal com fallback (ADR-016):** decisão S2:85 — "a partir de hoje o WhatsApp é o canal principal dos lembretes em todas as clínicas. SMS fica de fallback"; S2:86 — "o whatsapp só vai pra paciente com `aceita_whatsapp` marcado. sem aceite, ou se a mensagem falhar, sai SMS como antes"; motivo S2:87 — "faltas caíram de 18% pra 11%" e S2:94 — "o SMS é o 18% do piloto. é caro por mensagem e paciente lê muito menos que whatsapp"; alternativa S2:93 — "por que não ficamos só no SMS, já que funcionava?"; consequências: positiva S2:101 — "já teve 3 clínicas pedindo demo", desenho S2:90 — "com uma cadeia que tenta o whatsapp e cai pro sms", negativa S2:92 — "no app entra na próxima versão". Data: 2023-09-12 (S2:85; commit `16d93d2`). Amends ADR-006. Relates to ADR-007 e ADR-015.

### C23 — Remoção do canal de e-mail

- **Veredito:** não pede ADR. Não é decisão estrutural: o e-mail tinha deixado de ser o canal padrão em 2020 (`ecca671`), e `5b4aca3` só remove o código que já não era o canal padrão; nenhuma fonte comenta a remoção.

### C24 — Serviço de disponibilidade

- **Veredito:** não pede ADR. Evidente: não: refactor sem registro em nenhuma fonte (`e3b2252`, `8cd4f7d`). Estrutural: não muda componentes nem interfaces públicas.

### C25 — Deploy pela pipeline

- **Veredito:** não pede ADR neste conjunto. Evidente: não há registro da decisão (quem, quando, por quê). O que existe é a descrição do mecanismo: P1:32 — "O deploy é feito pela pipeline"; P1:58 — "A pipeline troca o código primeiro e migra depois." Needs Input total: data e motivo. Fica descrito no HLD como mecanismo atual e citado nas consequências da ADR-002.

### C26 — PostgreSQL como banco

- **Veredito:** não pede ADR. Evidente: não: A1:47 — "Banco: Postgres (o Rafael já deixou configurado)" constata um fato anterior à ata; não há registro de decisão. Se alguém quiser registrá-la, o motivo e as alternativas são Needs Input.

### Lista final de ADRs

| ADR | Candidato | Decisão (uma por ADR) | Data | Status | Relações |
|---|---|---|---|---|---|
| ADR-001 | C01 | Monolito Laravel com telas em Blade | 2019-04-01 | Accepted | relates to ADR-008 |
| ADR-002 | C02 | Isolamento por schema PostgreSQL por clínica | 2019-04-02 | Superseded | superseded by ADR-014; relates to ADR-009 |
| ADR-003 | C03 | Lembretes por e-mail em comando agendado síncrono | 2019-04-02 | Superseded | superseded by ADR-005 |
| ADR-004 | C06 | Implantação numa VPS única | 2019-04-02 | Superseded | superseded by ADR-010 |
| ADR-005 | C08 | Fila no Redis com worker dedicado para os lembretes | 2020-02-12 | Accepted | supersedes ADR-003; relates to ADR-007 |
| ADR-006 | C09 | SMS pelo Twilio como canal de lembrete | 2020-03-10 | Accepted | amended by ADR-016; relates to ADR-007 |
| ADR-007 | C10 | Interface `CanalLembrete` para os canais de lembrete | 2020-03-10 | Accepted | relates to ADR-005, ADR-006, ADR-015, ADR-016 |
| ADR-008 | C11 | API REST versionada na URL | 2021-02-17 | Accepted | relates to ADR-001, ADR-009 |
| ADR-009 | C12 | Token opaco do Sanctum na API | 2021-02-17 | Accepted | relates to ADR-008, ADR-014 |
| ADR-010 | C13 | Migração da VPS para a AWS | 2021-06-07 | Accepted | supersedes ADR-004 |
| ADR-011 | C16 | Anexos no S3 com URL temporária | 2021-08-10 | Accepted | relates to ADR-012 |
| ADR-012 | C17 | Sessões no Redis | 2021-08-10 | Accepted | relates to ADR-011 |
| ADR-013 | C18 | Criptografia de CPF e notas clínicas com hash de busca | 2022-05-04 | Accepted | (a ADR-014 depende dela) |
| ADR-014 | C19 | Schema único com `tenant_id` e escopo global | 2022-05-20 | Accepted | supersedes ADR-002; depends on ADR-013; relates to ADR-009 |
| ADR-015 | C22 | Canal WhatsApp pela Cloud API da Meta, sem BSP | 2023-09-05 | Accepted | relates to ADR-007, ADR-016 |
| ADR-016 | C22 | WhatsApp como canal principal, com SMS de fallback | 2023-09-12 | Accepted | amends ADR-006; relates to ADR-007, ADR-015 |

São 16 ADRs. A parada prevista para o dono revisar esta lista acontece antes de a S004 escrever qualquer ADR.

### Descartados pela regra dos 3 Es

| Candidato | Evidência | Estrutural | Evidente | Estável | Justificativa |
|---|---|---|---|---|---|
| C04 sessão em arquivo | `4cef92a`; D1:59 | sim | não | sim | padrão do framework, não decisão |
| C05 anexos em disco local | `33e9bfb`; D1:55 | sim | não | sim | descrição sem registro de decisão; disco padrão |
| C07 Sentry | `2bc64ae` | em parte | não | sim | adoção de ferramenta sem registro de decisão |
| C14 scheduler em contêiner | `d93c79b` | em parte | não | sim | só o compose de desenvolvimento |
| C15 duas instâncias | S1:113 | sim | não | sim | relato de ação, sem decisão registrada |
| C20 evento de status | `8aad4ed` | em parte | não | sim | sem registro de decisão nem de motivo |
| C21 Scout e Meilisearch | `a08461f`; S2:65-81 | sim | sim | não | teste de duas semanas, revertido |
| C23 remoção do canal de e-mail | `5b4aca3` | não | não | sim | consequência de outras decisões |
| C24 serviço de disponibilidade | `e3b2252` | não | não | sim | refactor sem registro |
| C25 deploy pela pipeline | `cad4e26`; P1:32 | sim | não | sim | sem registro de quando, nem de por quê |
| C26 PostgreSQL | `c5c258b`; A1:47 | sim | não | sim | fato anterior à ata, sem registro de decisão |

Além destes, todos os commits das categorias N0 a N11 (seção 3) ficam fora por não serem estruturais: funcionalidade, correção, dependência, ferramenta, ambiente, documentação, rotina de infraestrutura, layout e configuração.

## 3. Não candidatos

Commits que o censo não trata como decisões arquiteturais. Alguns têm discussão em rastro e estão anotados: é material para a lista de descartados do índice.

### N0 — Fora da janela da Horalis (2026)

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `c6caa5f` | 2026-10-09 | Camila Rocha | docs: exporta conversas, atas e e-mails para contexto/ |
| `683762f` | 2026-11-26 | PierryMedeiros | docs: enunciado do desafio |

### N1 — Funcionalidade ou regra de negócio

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `8859caf` | 2019-04-10 | Juliana Prado | cadastro de profissionais e servicos |
| `97b8ad5` | 2019-04-12 | Juliana Prado | disponibilidade dos profissinais |
| `f29ed12` | 2019-04-16 | Rafael Lima | pacientes: cadastro e listagem |
| `fb963ec` | 2019-04-18 | Juliana Prado | agenda do dia (wip) |
| `0c9512e` | 2019-04-23 | Juliana Prado | agenda do dia funcionando + criar agendamento |
| `a465cf8` | 2019-04-30 | Juliana Prado | mudar status do agendamento |
| `04b0814` | 2019-05-22 | Juliana Prado | testes basicos da agenda |
| `594b7f2` | 2019-05-28 | Juliana Prado | bloqueios de agenda (ferias, folga) |
| `4115d91` | 2019-07-05 | Juliana Prado | nao mandar lembrete pra agendamento cancelado |
| `d8f40fb` | 2019-07-15 | Juliana Prado | ficha do paciente com historico de consultas |
| `9f1bc34` | 2019-08-06 | Juliana Prado | filtro por profissional na agenda |
| `21df2bb` | 2019-10-02 | Juliana Prado | confirmacao antes de cancelar |
| `20ed8e7` | 2019-10-16 | Juliana Prado | feriados bloqueiam a agenda |
| `e28ebbc` | 2020-03-24 | Juliana Prado | teleconsulta: link no agendamento |
| `f6926c7` | 2020-03-26 | Juliana Prado | mostra link da teleconsulta na agenda |
| `b753a26` | 2020-04-02 | Marcos Teixeira | link da teleconsulta no lembrete |
| `81630eb` | 2020-04-15 | Juliana Prado | busca de pacientes por nome |
| `8b34128` | 2020-05-20 | Juliana Prado | bloqueio de varios dias de uma vez |
| `7be1f5e` | 2020-08-12 | Juliana Prado | navegacao entre dias na agenda wip |
| `873fa9f` | 2020-08-14 | Juliana Prado | navegacao entre dias na agenda |
| `fc66a73` | 2020-10-07 | Juliana Prado | status faltou e realizado |
| `7e10085` | 2021-04-20 | Juliana Prado | feat: senha do app na ficha do paciente |
| `1cd87ff` | 2021-07-13 | Beatriz Nogueira | feat(api): paginação na lista de agendamentos |
| `5da94bb` | 2021-10-05 | Beatriz Nogueira | feat(api): dados do profissional e do serviço no agendamento |
| `bc6e413` | 2022-04-11 | Beatriz Nogueira | feat: convênio no agendamento |
| `6ed6dce` | 2023-03-14 | Juliana Prado | feat: resumo do dia no topo da agenda |
| `7af58ab` | 2023-08-08 | Juliana Prado | feat: lista de espera |
| `9a2bd0e` | 2023-08-10 | Juliana Prado | feat: tela da lista de espera no painel |
| `3f24942` | 2023-11-14 | Juliana Prado | feat: avisa a lista de espera quando um agendamento é cancelado |
| `09c6423` | 2024-01-16 | Beatriz Nogueira | feat(api): reagendamento pelo app |
| `da7e7f6` | 2024-02-06 | Marcos Teixeira | feat: comando de relatório de faltas |
| `c9c0c54` | 2024-02-08 | Marcos Teixeira | feat: relatório de faltas por profissional |
| `6cffc93` | 2024-04-09 | Beatriz Nogueira | test(api): reagendamento |

### N2 — Correção de bug

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `bb17563` | 2019-06-11 | Juliana Prado | corrige validacao do horario de fim |
| `a0379fe` | 2019-11-20 | Juliana Prado | corigindo paginacao de pacientes |
| `7be0a67` | 2021-04-06 | Marcos Teixeira | fix(api): retorna 409 quando o horário já foi ocupado |
| `3c1ddda` | 2022-02-15 | Marcos Teixeira | fix: valida dígitos do cpf no cadastro |
| `a00525b` | 2022-03-15 | Beatriz Nogueira | fix(api): horários livres respeitam o fuso da clínica |
| `81c9949` | 2022-11-08 | Juliana Prado | fix: lembretes saindo 3h adiantados |
| `0ff7246` | 2022-11-22 | Beatriz Nogueira | fix(api): horários livres respeitam bloqueios |
| `70931e1` | 2023-02-07 | Beatriz Nogueira | fix(api): horários livres ignoram agendamentos cancelados |
| `92c28b7` | 2023-10-17 | Juliana Prado | fix: lista de espera ordenada por data de entrada |
| `c982411` | 2024-10-08 | Beatriz Nogueira | fix(api): 404 ao cancelar agendamento de outro paciente |
| `db89af8` | 2024-12-03 | Marcos Teixeira | fix: relatório de faltas contava cancelados |
| `c068e49` | 2025-04-15 | Marcos Teixeira | fix: lembrete para agendamento confirmado |
| `9b91cf8` | 2025-06-10 | Beatriz Nogueira | fix(api): rejeita data no passado na busca de horários |

### N4 — Dependência ou upgrade de framework

Rastro: S1:154-158 (Laravel 10 e PHP 8.2 em 2023-07; composer.lock versionado).

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `5f57d55` | 2019-12-10 | Rafael Lima | upgrade pro laravel 6 + php 7.4 |
| `607f9c8` | 2019-12-12 | Juliana Prado | ajustes depois do upgrade (helpers de string) |
| `eb3dad3` | 2020-06-10 | Rafael Lima | atualiza dependencias |
| `2069974` | 2021-01-12 | Rafael Lima | chore: upgrade para laravel 8 e php 8.0 |
| `110855e` | 2021-01-14 | Juliana Prado | fix: seeders e factories no formato do laravel 8 |
| `70b1928` | 2021-12-07 | Marcos Teixeira | chore: atualiza dependências |
| `9cae2ef` | 2022-09-13 | Rafael Lima | chore: upgrade para laravel 9 e php 8.1 |
| `d83fcc2` | 2022-09-15 | Thiago Fonseca | fix: ajustes para o flysystem 3 |
| `30f1859` | 2022-12-06 | Marcos Teixeira | chore: atualiza dependências |
| `40d1dc9` | 2023-07-11 | Rafael Lima | chore: upgrade para laravel 10 e php 8.2 |
| `9e96e89` | 2023-07-13 | Beatriz Nogueira | fix: tipos de retorno depois do upgrade |
| `4e03756` | 2024-09-24 | Thiago Fonseca | chore(deps): sentry-laravel 4 |

### N5 — Ferramenta de desenvolvimento

Rastro: S2:49-58 (troca do php-cs-fixer pelo Pint em 2023-01).

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `d747518` | 2019-04-25 | Rafael Lima | php-cs-fixer no projeto |
| `d179407` | 2023-01-10 | Marcos Teixeira | chore: troca php-cs-fixer pelo pint |
| `97ab0bf` | 2023-01-10 | Marcos Teixeira | style: aplica o pint em todo o código |

### N6 — Ambiente ou configuração de desenvolvimento

Rastro: S1:177-178 (entrypoint do compose em 2025-03).

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `e97c959` | 2019-06-19 | Juliana Prado | seed pra desenvolvimento |
| `dedbf7d` | 2021-02-09 | Beatriz Nogueira | chore: ajusta ambiente local |
| `9ca4b39` | 2024-06-11 | Rafael Lima | chore: remove mailhog do compose |
| `d1d3c8e` | 2024-08-20 | Camila Rocha | chore: ajusta .env.example |
| `eff7ee9` | 2025-03-11 | Thiago Fonseca | chore(infra): entrypoint aguarda o postgres e roda migrations |
| `d6c4aec` | 2025-05-13 | Camila Rocha | chore: seed com datas relativas ao dia |
| `23ac85a` | 2025-07-08 | Thiago Fonseca | chore(infra): bucket criado na subida do s3 local |
| `5bedfc9` | 2025-10-14 | Thiago Fonseca | chore: testes usam o banco horalis_test |
| `989d7cc` | 2025-11-18 | Camila Rocha | chore: imagens do compose com tag fixa |

### N7 — Documentação

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `fd9a487` | 2019-06-14 | Rafael Lima | documentação da arquitetura |
| `dd800dc` | 2019-07-03 | Rafael Lima | atualiza doc de arquitetura |
| `ec48c0a` | 2019-07-24 | Rafael Lima | readme com setup local |
| `3d4d4ac` | 2020-02-04 | Marcos Teixeira | atualiza readme do setup |
| `a3612e0` | 2022-04-14 | Thiago Fonseca | docs: postmortem do deploy de 12/04 |
| `dafd64b` | 2025-09-16 | Camila Rocha | docs: atualiza readme |

### N8 — Operação e rotina de infraestrutura

Rastro: S1:159-160 (atualização do RDS em 2024-02).

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `3f8c39d` | 2021-06-22 | Thiago Fonseca | feat: rota de health check |
| `ea99585` | 2022-01-18 | Thiago Fonseca | chore(infra): postgres 13 no compose |
| `3962b4f` | 2023-04-11 | Thiago Fonseca | chore(infra): redis 7 e postgres 15 |
| `c83bd4a` | 2024-05-14 | Rafael Lima | chore(infra): postgres 16 |
| `239b90b` | 2024-11-12 | Thiago Fonseca | chore(infra): gzip no nginx |

### N9 — Layout e interface visual

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `5a498bb` | 2019-04-04 | Juliana Prado | layout base do painel |
| `d35a471` | 2019-06-28 | Juliana Prado | ajustes de layout na agenda |
| `6bf72e2` | 2020-11-04 | Marcos Teixeira | ajustes no layout do painel |
| `9a0c509` | 2021-11-09 | Juliana Prado | feat: cor por status na agenda |
| `034da54` | 2025-08-12 | Marcos Teixeira | style: ajustes de layout no painel |

### N10 — Configuração pontual

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `9657955` | 2019-04-03 | Rafael Lima | config pt-br e timezone de sp |
| `abd9fdd` | 2019-08-20 | Rafael Lima | log diario |
| `9a30a65` | 2020-01-15 | Juliana Prado | feriados de 2020 |

### N11 — Ajuste de parâmetros operacional

Rastro: S1:162-169 (timeout, tentativas e backoff dos jobs em 2024-03).

| Commit | Data | Autor | Assunto |
|---|---|---|---|
| `83763e2` | 2024-03-12 | Thiago Fonseca | chore: ajusta timeout, tries e backoff dos jobs |

## 4. Índice dos rastros por trecho

Prova de leitura integral: cada trecho de cada rastro, com o assunto. "Sem interesse" é conversa que não trata do sistema.

| Rastro | Linhas | Assunto |
|---|---|---|
| A1 | 1-16 | Cabeçalho, participantes e pauta |
| A1 | 18-30 | Objetivo e prazo do MVP; fora do MVP: app do paciente, pagamento, prontuário, convênios |
| A1 | 32-43 | Stack: C01 |
| A1 | 45-51 | Outros pontos: C26, C06, C03; processo (branch protegida) |
| A1 | 53-64 | LGPD e isolamento: C02 |
| A1 | 66-85 | Responsabilidades e próximos passos |
| A2 | 1-19 | Cabeçalho e contexto: C19 |
| A2 | 21-62 | Quatro opções avaliadas e a escolhida: C19 |
| A2 | 64-72 | Condição de criptografia: C18 e C19 |
| A2 | 74-88 | Responsáveis e prazos: C19 |
| E1 | 1-40 | E-mail da DPO: C18; contexto de C19 |
| E1 | 42-65 | Resposta de Rafael e encaminhamento: C18 |
| S1 | 1-10 | Abertura do canal, C02, C03, MVP no ar |
| S1 | 12-44 | Fila: C08 |
| S1 | 46-66 | SMS: C09 e C10 |
| S1 | 68-78 | Disco da VPS, status do agendamento, deploy em sexta: sem interesse |
| S1 | 80-101 | API: C11 e C12 |
| S1 | 103-111 | Chegada do Thiago, AWS (C13), nome de branch |
| S1 | 113-134 | Segunda instância, S3 e sessões: C15, C16, C17 |
| S1 | 136-152 | Push notification (sem commit), Postman, incidente de 2022, postmortem, log do comando (C02), ata, janela de migração (C19), staging, congelamento |
| S1 | 154-160 | Laravel 10 (N4), API na v1 (C11), RDS (N8) |
| S1 | 162-169 | Timeout dos jobs: N11 |
| S1 | 171-178 | Saída do Rafael, chegada da Camila, compose (N6) |
| S2 | 1-23 | Recados gerais e comunicação do incidente: sem interesse |
| S2 | 25-42 | Lembretes adiantados por fuso: consequência de C19 (correção em N2) |
| S2 | 43-63 | Festividades, Pint (N5), café: sem interesse |
| S2 | 65-81 | Busca com Scout e Meilisearch: C21 |
| S2 | 82-84, 106-108 | Recados: sem interesse |
| S2 | 85-102 | WhatsApp: C22 |
| S2 | 103-105 | Custo de infra e motivo da unificação: C19 |
| S2 | 109-127 | Saída da Juliana e do Rafael, chegada da Camila, congelamento, 900 clínicas |
| D1 | 1-19 | Visão geral: C01 |
| D1 | 21-37 | Banco e clínicas: C02 e C26 |
| D1 | 39-45 | Regras da agenda: sem decisão arquitetural |
| D1 | 47-51 | Lembretes: C03 |
| D1 | 53-55 | Anexos: C05 |
| D1 | 57-59 | Autenticação: C04 |
| D1 | 61-65 | Infraestrutura e deploy: C06 |
| D1 | 67-70 | Planos de 2019: app em React Native com API GraphQL; agenda em microsserviço em 2020 |
| P1 | 1-23 | Resumo e impacto do incidente |
| P1 | 25-32 | Infraestrutura: C13, C15, C25 |
| P1 | 34-51 | Linha do tempo do incidente |
| P1 | 53-61 | Causa raiz: C02 e C25 |
| P1 | 63-74 | O que funcionou e o que não funcionou: C08, C25 |
| P1 | 76-87 | Ações: C19, C02 |

## 5. Menções em rastro sem commit correspondente

- "PR de push notification do app" (S1:136-137, 2021-11-03): nenhum commit no histórico trata de notificação por push.
- "Pausar o worker automaticamente durante deploys com migration de tenant" (P1:83, prazo 2024-04-29): nenhum commit com esse assunto.
- "Alerta no Sentry quando um mesmo erro passar de 500 eventos em 5 minutos" (P1:84): configuração fora do repositório.
- Atualização do RIPD (E1:30, A2:86): documento externo.

## 6. Pontos de atenção para as próximas sessões

1. **Motivo da unificação (C19).** A2:62 registra que a economia de infra "não foi motivo da escolha". S2:103-105, de 2023-10-17, atribui a unificação à economia no RDS. S003 decide se é divergência a registrar.
2. **Planos de 2019 que não se cumpriram.** D1:69 previa API GraphQL e D1:70 previa a agenda em microsserviço em 2020. S1:82-87 mostra a escolha por REST dentro do monólito. Nenhuma fonte registra uma decisão explícita sobre não separar a agenda.
3. **Datas antes das atas.** Os commits `c5c258b` e `92b00f0` são de 2019-04-01; a ata que registra a decisão é de 2019-04-02. O primeiro registro é o commit.
4. **Bug de fuso.** S2:32-33 diz que a comparação em UTC "veio na reescrita do comando na unificação, em junho". É consequência da C19.
5. **Ordem do deploy.** P1:58 atribui parte do incidente à ordem da pipeline (código antes da migration). Cai na C25 e nas consequências da C02.
6. **Credenciais no ambiente.** S1:62 menciona credenciais do Twilio no `.env` de produção, passadas por cofre de senhas. É material para a seção de segurança e riscos do HLD.
7. **Volumetria citada.** A2:16 (380 clínicas em 2022-05, previsão de 600 até o fim de 2023), P1:11 (380 schemas), S2:78 (maior clínica com uns 30 mil pacientes), S2:125 (900 clínicas ativas em 2025-02).
