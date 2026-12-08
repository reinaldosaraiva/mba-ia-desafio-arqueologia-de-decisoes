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
