# ADR-011: Anexos no S3 com URL temporária

- **Status:** Accepted
- **Data:** 2021-08-10
- **relates to:** [ADR-010](ADR-010-migracao-da-vps-para-a-aws.md), [ADR-012](ADR-012-sessoes-no-redis.md)

## Contexto

Até então, os exames e documentos enviados pela recepção ficavam no disco local do servidor:

- `docs/ARQUITETURA.md:55` — "Exames e documentos enviados pela recepção ficam no disco local do servidor"

Em agosto de 2021, uma segunda instância da aplicação entrou atrás do balanceador e os anexos passaram a dar erro:

- `contexto/slack/arquitetura.md:113` — "subi ontem no fim do dia a segunda instância da aplicação atrás do balanceador"
- `contexto/slack/arquitetura.md:114` — "o exame que a recepção subiu de manhã dá 404 quando abre"
- `contexto/slack/arquitetura.md:116` — "anexo vai pra storage/app/anexos, disco local do servidor. upload caiu numa instância e o download na outra"

## Opções consideradas

**Needs Input:** nenhuma fonte registra que alternativas foram consideradas para o armazenamento dos anexos.

## Decisão

Guardar os anexos no S3 e entregar o download por URL temporária:

- `contexto/slack/arquitetura.md:121` — "anexos vão pro S3. download por URL pré-assinada (`temporaryUrl`), expirando em poucos minutos. o arquivo nunca fica público"
- `contexto/slack/arquitetura.md:123` — "bucket com bloqueio de acesso público e criptografia, e uma role pra aplicação só com put/get nele"
- `contexto/slack/arquitetura.md:125` — "o disco s3 (minio no compose de dev) e um comando pra copiar o que já tá em storage/app/anexos"

O motivo registrado é o problema acima: o arquivo subia numa instância e era procurado em outra. A segunda instância foi possível depois da migração para a AWS ([ADR-010](ADR-010-migracao-da-vps-para-a-aws.md)). A implementação vai de `72295a3` (2021-08-10) a `220dd2e` (2021-08-12).

## Consequências positivas

- `contexto/slack/arquitetura.md:131` — "anexos copiados (uns 41 mil arquivos), sessão no redis, duas instâncias de volta no balanceador"
- `contexto/slack/arquitetura.md:132` — "testei upload e download alternando instância, tudo ok"

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `72295a3` (2021-08-10), `1eec607` (2021-08-11), `220dd2e` (2021-08-12), `6ac7756` (2021-08-24), `e1f518b` (2021-09-14).
- Arquivos: `app/Anexos/ArmazenamentoAnexos.php`, `config/filesystems.php`, `docker-compose.yml`, `composer.json`.
- Rastros: `contexto/slack/arquitetura.md` (linhas 113 a 134), `docs/ARQUITETURA.md` (linha 55).
