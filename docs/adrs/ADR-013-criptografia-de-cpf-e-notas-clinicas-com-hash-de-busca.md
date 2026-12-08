# ADR-013: Criptografia de CPF e notas clínicas com hash de busca

- **Status:** Accepted
- **Data:** 2022-05-04
- **relates to:** [ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)

## Contexto

A equipe avaliava unificar os dados das clínicas e consultou a Encarregada de Dados (DPO). Em 2022-05-03 ela respondeu por escrito:

- `contexto/emails/2022-05-03-dpo-criptografia.md:14` — "a equipe está avaliando deixar de separar cada clínica no seu próprio espaço dentro do banco e passar a guardar os dados de todas as clínicas juntos"
- `contexto/emails/2022-05-03-dpo-criptografia.md:14` — "isso não é proibido, mas muda o nível de proteção que hoje vem "de graça" pela separação."

## Opções consideradas

1. **Contar só com a criptografia em repouso do banco gerenciado**, descartada como suficiente:
   - `contexto/emails/2022-05-03-dpo-criptografia.md:19` — "A criptografia em repouso do banco gerenciado não basta."
   - `contexto/emails/2022-05-03-dpo-criptografia.md:20` — "Não protege contra acesso pela aplicação nem contra consultas"
   - `contexto/emails/2022-05-03-dpo-criptografia.md:20` — "Com tudo numa base só, é exatamente esse cenário que precisamos reduzir."
2. **Criptografia de campo pela aplicação, com hash com chave para a busca** (escolhida):
   - `contexto/emails/2022-05-03-dpo-criptografia.md:16` — "Notas clínicas e CPF precisam de criptografia em nível de campo."
   - `contexto/emails/2022-05-03-dpo-criptografia.md:23` — "Como o CPF criptografado não pode ser pesquisado diretamente"

## Decisão

Gravar CPF e notas clínicas já criptografados pela aplicação, campo a campo, e manter a busca por CPF com um hash calculado com chave secreta. Rafael aderiu em 2022-05-04:

- `contexto/emails/2022-05-03-dpo-criptografia.md:47` — "**Data:** 2022-05-04 (quarta-feira), 09:15"

- `contexto/emails/2022-05-03-dpo-criptografia.md:52` — "Vamos fazer a criptografia de CPF e notas clínicas antes de qualquer unificação, com o hash para a busca por CPF do jeito que você descreveu."

O desenho adotado, registrado na ata de 20 de maio:

- `contexto/atas/2022-05-20-reuniao-tenancy.md:68` — "`cpf` e `notas_clinicas` com o cast `encrypted` do Laravel;"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:69` — "coluna `cpf_hash` (HMAC-SHA256 com chave própria) para a busca por CPF;"
- `contexto/atas/2022-05-20-reuniao-tenancy.md:70` — "dados existentes convertidos em todos os schemas."

A condição de ordem imposta pela DPO:

- `contexto/emails/2022-05-03-dpo-criptografia.md:26` — "Não recomendo fazer as duas coisas ao mesmo tempo"

A implementação vai de `1be1d22` (2022-05-10) a `1896d92` (2022-05-17). A unificação do banco ([ADR-014](ADR-014-schema-unico-com-tenant-id-e-escopo-global.md)) só começou depois desta decisão.

## Consequências positivas

- `contexto/emails/2022-05-03-dpo-criptografia.md:17` — "quem olhar diretamente a tabela vê apenas um texto embaralhado, e só a aplicação, com a chave, consegue ler."
- `contexto/emails/2022-05-03-dpo-criptografia.md:22` — "A busca por CPF precisa continuar funcionando." A busca passou a usar o hash no commit `98ff77d` (2022-05-12).
- `contexto/atas/2022-05-20-reuniao-tenancy.md:72` — "Os casts e o `cpf_hash` já estão em produção desde 17/05 (Rafael e Juliana)."

## Consequências negativas

**Needs Input:** não há registro de consequências negativas dessa decisão.

## Evidências

- Commits: `1be1d22` (2022-05-10), `98ff77d` (2022-05-12), `1896d92` (2022-05-17), `0b019de` (2022-05-24, testes).
- Arquivos: `app/Criptografia/HashCpf.php`, `app/Models/Paciente.php`, `app/Models/Agendamento.php`, `app/Console/Commands/CriptografarDadosPacientes.php`.
- Rastros: `contexto/emails/2022-05-03-dpo-criptografia.md` (linhas 14 a 26, 47 e 52), `contexto/atas/2022-05-20-reuniao-tenancy.md` (linhas 68 a 72).
