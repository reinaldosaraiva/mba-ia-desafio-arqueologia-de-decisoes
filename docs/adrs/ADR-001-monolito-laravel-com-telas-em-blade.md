# ADR-001: Monolito Laravel com telas em Blade

- **Status:** Accepted
- **Data:** 2019-04-01
- **relates to:** [ADR-008](ADR-008-api-rest-versionada-na-url.md)

## Contexto

A Horalis começou como um MVP com prazo fechado para três clínicas parceiras. A ata do kickoff técnico registra o prazo:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:28` — "Prazo: **três meses**, com as clínicas parceiras usando em produção no começo de julho."

A decisão foi tomada antes da reunião: os dois primeiros commits do repositório já são o projeto Laravel sem o front-end do skeleton (`c5c258b` e `92b00f0`, ambos de 2019-04-01). A ata do dia seguinte a registra como decidida e explica o porquê.

## Opções consideradas

1. **Monólito em PHP com Laravel, telas renderizadas no servidor em Blade, sem front-end separado** (escolhida).
2. **Back-end em Node com uma SPA em React**, descartada:
   - `contexto/atas/2019-04-02-kickoff-tecnico.md:42` — "**Alternativa considerada:** back-end em Node com uma SPA em React."
   - `contexto/atas/2019-04-02-kickoff-tecnico.md:43` — "**Descartada** porque ninguém do time tem experiência real com essa combinação e o prazo do MVP não comporta a curva de aprendizado."

## Decisão

Construir o sistema como um monólito Laravel, com o painel em Blade e sem front-end separado nem build de JavaScript. O commit `92b00f0` removeu os arquivos de front-end do skeleton, entre eles `package.json`, `webpack.mix.js` e `resources/js/app.js`.

- `contexto/atas/2019-04-02-kickoff-tecnico.md:34` — "**Decidido:** um monólito em **PHP com Laravel**, com as telas renderizadas no servidor em **Blade**. Sem front-end separado."
- `docs/ARQUITETURA.md:11` — "É um monólito Laravel (5.8) com as telas renderizadas no servidor em Blade."

Motivos registrados na ata:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:38` — "o time (Rafael e Juliana) domina PHP e Laravel e já entregou projetos assim;"
- `contexto/atas/2019-04-02-kickoff-tecnico.md:39` — "com três meses de prazo, não há espaço para aprender stack nova nem para manter dois projetos (API + front);"
- `contexto/atas/2019-04-02-kickoff-tecnico.md:40` — "as telas do MVP são formulários e listagens, sem necessidade de interface muito dinâmica."

Em 2021, a API do app do paciente entrou nesse mesmo monólito ([ADR-008](ADR-008-api-rest-versionada-na-url.md)).

## Consequências positivas

Os benefícios esperados eram os próprios motivos da decisão: um time que já dominava a stack, um prazo que não comportava manter dois projetos e telas de formulário e listagem.

**Needs Input:** não há registro, em nenhuma fonte, de consequências positivas observadas depois de 2019.

## Consequências negativas

Ressalva registrada na ata:

- `contexto/atas/2019-04-02-kickoff-tecnico.md:43` — "Rafael comentou que pode fazer sentido rever no futuro se houver app ou front mais rico, mas não agora."

**Needs Input:** não há registro de consequências negativas observadas.

## Evidências

- Commits: `c5c258b` (2019-04-01, projeto inicial), `92b00f0` (2019-04-01, remoção do front-end do skeleton).
- Arquivos: `composer.json`, `resources/views/layouts/painel.blade.php`.
- Rastros: `contexto/atas/2019-04-02-kickoff-tecnico.md` (linhas 28 a 43), `docs/ARQUITETURA.md` (linha 11).
