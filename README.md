# Arqueologia de Decisões da Horalis

Este repositório é a entrega do desafio do módulo Design Docs com IA: as decisões arquiteturais da Horalis reconstruídas de 2019 a 2025, o retrato do sistema como ele está hoje e a história de como a IA foi conduzida para produzir isso sem inventar. O enunciado original está no [repositório base, no commit `683762f`](https://github.com/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/blob/683762f/README.md).

## Onde está cada parte e a ordem de leitura

| Ordem | O quê | Onde |
|---|---|---|
| 1 | Índice das decisões: lista, linha do tempo, grafo de relações e o que foi avaliado e ficou de fora | [`docs/adrs/README.md`](docs/adrs/README.md) |
| 2 | As 16 ADRs, de 2019 a 2023, com ciclo de vida e evidências | [`docs/adrs/`](docs/adrs/) |
| 3 | O retrato do sistema atual (HLD) | [`docs/HLD.md`](docs/HLD.md) |
| 4 | Os diagramas C4 de contexto, containers e componentes | [`docs/c4/horalis-c1.puml`](docs/c4/horalis-c1.puml), [`docs/c4/horalis-c2.puml`](docs/c4/horalis-c2.puml), [`docs/c4/horalis-c3.puml`](docs/c4/horalis-c3.puml) |
| 5 | Este relato do processo | este arquivo |

Para usar este material como contexto de trabalho (humano ou de agente), comece pelo índice e pela ADR da área antes de mexer nela. Uma ADR com status `Superseded` descreve uma decisão que já foi desfeita. O que as fontes não explicam está marcado como **Needs Input** em cada ADR: não complete com o que parece razoável.

## Quem fez o quê

Eu dirigi o trabalho e aprovei cada parada. Quem investigou, escreveu e conferiu foi um agente de código (o harness pi, com o modelo glm-5.4), em sete sessões de trabalho, com dois modelos externos como contrapeso e um conjunto de checagens mecânicas que não depende de modelo nenhum. Este relato descreve o que aconteceu de fato, inclusive os erros do agente. Os registros completos de cada sessão (censo, linha do tempo, prompts, respostas e recibos) ficaram fora da entrega, na branch `reentry/P001` deste fork, na pasta `plans/`.

## Ferramentas de IA e o papel de cada uma

| Ferramenta | Papel |
|---|---|
| pi com glm-5.4 (provider zai) | Agente condutor e único escritor: leu as fontes, escreveu os prompts, produziu os textos e conferiu cada afirmação. |
| Skills do MAS (`decide`, `master`, `reentry`, `ask`, `mas-review`, `commit`) | Estrutura do trabalho: avaliação de complexidade, plano em sessões, estado em arquivos, despacho de modelos e commits. |
| SubQ Savant 1.4, por `ask subq` (read-only) | Segunda leitura, de outro fornecedor: um verificador cego do plano e um passe independente para listar as decisões só com as fontes. |
| SubQ Savant 1.4, por `mas-validate` | Validador cruzado das ADRs e, no fim, da entrega inteira. |
| Jev (`jev-1.13.0`, pelo `mas-harness`) | Uma única consulta consultiva, sobre a divergência de motivo de uma decisão. |
| git | Fonte dos fatos: o que mudou, quando e em qual arquivo. Nenhum modelo foi usado nessa camada. |
| Scripts próprios em Python | Checagem mecânica: cada hash, cada caminho e cada citação literal contra os arquivos; nomes, datas, seções e relações das ADRs; compilação dos diagramas. |
| PlantUML 1.2026.10, gitleaks, gh | Compilação dos diagramas C4, varredura de segredos antes de cada commit e criação do fork. |

## A ordem da investigação

1. **Dimensionar.** Li o enunciado, o documento de arquitetura de 2019 e o postmortem, contei o histórico (163 commits: 161 de 2019 a 2025 e dois de 2026, a exportação do contexto e o enunciado) e os rastros (sete arquivos, 700 linhas).
2. **Decidir o método.** Antes de escrever qualquer coisa, comparei três caminhos e escolhi um: fatos pelo git, motivo por rastro com citação literal, e modelo só propondo. A regra foi: se não tem fonte, vira Needs Input.
3. **Dividir em sete sessões**, cada uma fechando com evidência em arquivo antes de abrir a seguinte: censo, linha do tempo, porquê, ADRs, índice, HLD com C4, e este relato com a entrega.
4. **Censo.** Exportei o histórico inteiro e li os sete rastros com número de linha. Classifiquei os 163 commits um a um: 71 atrás de 26 candidatos a decisão, 92 como outra coisa (funcionalidade, correção, dependência, ferramenta).
5. **Linha do tempo.** Para cada candidato, conferi por comando o primeiro registro, o último commit, o estado no código atual e as relações com outros candidatos.
6. **O porquê.** Voltei aos rastros e montei, para cada candidato, o mapa do motivo com 133 citações literais; foi dele que as ADRs saíram. Um modelo externo fez o mesmo trabalho sem ver o meu resultado, e eu comparei os dois: ele trouxe 14 decisões, três delas com erro de rótulo ou de fato que eu corrigi. Apliquei a regra dos 3 Es: 15 candidatos viraram as 16 ADRs (um deles rendeu duas, por serem duas decisões em datas diferentes) e 11 ficaram registrados como avaliados e descartados.
7. **ADRs, índice, HLD e C4.** Escrevi cada parte a partir do que já estava conferido, com link entre elas, e submeti as ADRs ao validador cruzado.
8. **Entrega.** Montei a `main` só com as quatro superfícies permitidas, submeti o conjunto final ao validador e publiquei.

## O que segurou a IA

- **Cada afirmação de fato saiu de um comando**, não de um modelo: `git cat-file`, `git log --diff-filter`, `git show`.
- **Cada frase de rastro citada foi conferida por comando**: 178 citações nas ADRs, mais as do índice e do HLD. Uma letra maiúscula a mais já derrubava a checagem.
- **Modelo nenhum validou o próprio texto.** Quem escreveu foi glm-5.4; quem revisou foi SubQ, de outro fornecedor.
- **O passe independente foi cego**: o modelo externo recebeu as fontes e nunca o meu censo.
- **O que faltou ficou faltando.** Motivo, alternativa ou consequência sem fonte viraram Needs Input, não palpite.

## Prompts

Dois dos prompts que conduziram o trabalho. Os textos abaixo são cópias exatas de trechos do que foi enviado.

### Prompt 1: verificador cego do plano

Adaptei o modelo de prompt da skill `master`. Ele recebeu só a diretiva e um inventário neutro de caminhos, nunca o rascunho do plano, para rederivar o escopo e apontar o que faltava. Achou três pontos que o rascunho não deixava explícitos.

```text
Voce e um verificador cego de roadmap (read-only). Entrada: (1) a diretiva original do dono, verbatim; (2) um inventario neutro de paths do repo. Re-derive de forma independente o escopo executavel que um roadmap fiel a diretiva DEVE conter: entregaveis concretos, superficies tocadas, riscos. Nao proponha design detalhado; apenas o escopo. Nao assuma acesso a nenhum rascunho de plano.

Diretiva verbatim:
"""
Desafio referente ao módulo Design Docs com IA.

[... aqui ia o enunciado completo: 222 linhas, cópia idêntica ao README.md do commit 683762f ...]

---
Mensagens seguintes do dono na mesma conversa (verbatim):
vamos usar MAS/Reentry/Jev/Skills/Subq
Yes
"""

Inventario de paths:
.dockerignore
.editorconfig
.env.example
.gitattributes
.gitignore
app/
artisan
bootstrap/
composer.json
composer.lock
config/
contexto/
database/
docker-compose.yml
docker/
docs/
lang/
phpunit.xml
pint.json
public/
README.md
resources/
routes/
storage/
tests/
```

### Prompt 2: passe independente das decisões

Escrevi do zero. O modelo recebeu o histórico e os sete rastros inteiros, cada linha numerada, e uma lista fechada de campos para preencher, com a instrução de escrever "NAO REGISTRADO" quando a fonte não respondesse. Não recebeu o meu censo. Devolveu 14 decisões; nenhuma citação inventada, três erros de rótulo ou de fato.

```text
Você é um auditor independente de decisões de arquitetura (read-only). Você recebe (1) o histórico de commits de um repositório e (2) sete documentos de contexto: duas atas (A1, A2), um e-mail (E1), dois canais de Slack (S1, S2), um documento de arquitetura (D1) e um postmortem (P1). Cada documento vem entre as marcas "===== INICIO ID" e "===== FIM ID", e cada linha dele vem no formato "ID|número| texto".

Tarefa: liste as decisões de arquitetura e de infraestrutura que essas fontes mostram, de 2019 a 2025. Para cada decisão, escreva uma subseção "## Dnn — <decisão em uma frase>" com estes campos:

- data_do_primeiro_registro: AAAA-MM-DD do commit ou da linha de documento mais antiga que registra a decisão, dizendo qual é
- commits: hashes que implementam a decisão, do primeiro ao último
- documento: ID e linhas que registram a decisão (por exemplo S1|12-35), ou "nenhum"
- motivo: a frase do documento que diz o porquê, transcrita literalmente entre aspas, com ID e linha; ou "NAO REGISTRADO"
- alternativas: as alternativas consideradas, transcritas literalmente entre aspas, com ID e linha; ou "NAO REGISTRADO"
- desfeita_ou_alterada: se a decisão foi revertida, substituída ou alterada depois: commits e linhas que mostram isso; ou "nao"
- divergencia: se duas fontes discordam sobre o motivo: as duas transcrições com ID e linha; ou "nao"

Regras:
1. Não invente. Se a fonte não diz o motivo ou a alternativa, escreva "NAO REGISTRADO". Não complete com o que parece razoável.
2. Não liste correção de bug, funcionalidade de negócio, upgrade de dependência, formatação, configuração de ambiente de desenvolvimento nem rotina de operação.
3. Inclua decisões revertidas, decisões testadas e abandonadas e decisões cujo motivo ninguém registrou.
4. Cada decisão é uma só: não junte duas num item.
5. Ao final, inclua a seção "## Sem evidência suficiente", com o que parece decisão mas não tem commit nem documento que a sustente.
6. Cite as linhas pelo número que aparece no documento. Não cite linha que você não leu.
```

## Erros da IA que eu peguei

Treze erros estão registrados no processo. Estes são os mais reveladores. "Conferência" quer dizer uma checagem que não depende de modelo.

1. **Motivo trocado pelo SubQ.** No passe independente, o campo "motivo" da fila no Redis trouxe a frase que rejeita o driver `database` (linha 25 do canal #arquitetura). **Evidência:** `contexto/slack/arquitetura.md:14` — "como o cron chama a cada 10 min, a próxima execução começa antes da anterior acabar e as duas pegam os mesmos agendamentos" **Correção:** o problema virou o motivo e a comparação entre drivers virou as alternativas, na [ADR-005](docs/adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md).
2. **Alternativa que não era alternativa.** O mesmo passe listou como alternativa da criptografia a frase "Não recomendo fazer as duas coisas ao mesmo tempo", que é uma condição de ordem. **Evidência:** `contexto/emails/2022-05-03-dpo-criptografia.md:26` — "Não recomendo fazer as duas coisas ao mesmo tempo"; logo antes, a DPO descarta outra opção, a criptografia em repouso. **Correção:** feita na [ADR-013](docs/adrs/ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md). A citação estava certa; o rótulo é que estava errado, e a conferência automática não pega rótulo.
3. **Commit ignorado.** O passe afirmou que nenhum commit registra a migração para a AWS. **Evidência:** `git show 69b2887` (2021-05-11) ajusta a aplicação para rodar atrás do balanceador. **Correção:** esse commit entrou como primeiro registro na [ADR-010](docs/adrs/ADR-010-migracao-da-vps-para-a-aws.md).
4. **Frase transcrita com maiúscula.** Escrevi "O SMS é outra implementação." e o rastro tem: `contexto/slack/arquitetura.md:57` — "o SMS é outra implementação. quando vier whatsapp é só mais uma" **Evidência:** a checagem de citações devolveu "citação não encontrada". **Correção:** minúscula, igual à fonte.
5. **Nome de biblioteca tomado por caminho.** Escrevi o nome de uma biblioteca entre marcas de código na ADR-009; o verificador tratou como caminho de arquivo e rejeitou, porque não existe no repositório. **Evidência:** "caminho existe no HEAD ou na main: falha". **Correção:** sem marcas de código. Um avaliador mecânico faria o mesmo.
6. **Elemento que não existe na biblioteca.** Usei um tipo de nó que só existe no projeto C4-PlantUML, não na biblioteca C4 embutida no PlantUML. **Evidência:** o `-checkonly` apontou erro na linha 10 do diagrama de containers. **Correção:** troquei por um container rotulado como infraestrutura.
7. **Oito imprecisões apontadas pelo validador cruzado**, entre elas datas dadas como certas sem estar escritas na ADR e a remoção do canal de e-mail classificada como consequência de uma decisão com a qual nenhuma fonte a liga. **Evidência:** os oito achados do validador, cada um conferido na fonte. **Correção:** as oito, antes do commit.

## O que ficou de fora e o que continua em aberto

- **Fora, por julgamento:** onze candidatos com evidência que não passaram na regra dos 3 Es, entre eles a busca com Scout e Meilisearch, testada por três semanas e revertida. A justificativa de cada um está no índice.
- **Needs Input:** motivo, alternativa ou consequência que nenhuma fonte respondeu. O índice reúne todos, com o link da ADR correspondente.
- **Limites desta entrega:**
  - os diagramas C4 compilam e renderizam sem erro, mas não foram revisados visualmente;
  - o grafo do índice foi conferido contra os metadados, mas não visto renderizado;
  - o retrato da infraestrutura de produção vem de um rastro de 2022, porque ela não está no repositório;
  - este relato foi escrito pelo mesmo agente que fez o trabalho, a partir do registro de cada sessão; a revisão humana é de quem assina a entrega.
