# P001 — Registro do processo

Registro cronológico de como a IA foi conduzida neste trabalho. É a fonte do `README.md` da raiz (o "README do processo"). Só entra aqui o que aconteceu de fato e foi conferido.

## Ambiente

- Data de início: 2026-12-08.
- Harness (coordenador e único escritor): pi (`PI_CODING_AGENT`), modelo `glm-5.4` pelo provider `zai`, raciocínio `max`.
- Repo base: `devfullcycle/mba-ia-desafio-arqueologia-de-decisoes`, último commit `683762f`.
- Fork de entrega: `reinaldosaraiva/mba-ia-desafio-arqueologia-de-decisoes` (remote `fork`).
- Branch de trabalho: `reentry/P001` (guarda `plans/`); a `main` recebe só as entregas.

## Ferramentas e papel de cada uma

| Ferramenta | Papel |
|---|---|
| pi + glm-5.4 (zai) | Condutor: decide o que investigar, escreve os prompts, confere cada afirmação contra as fontes e escreve as entregas. |
| Skills do MAS (`decide`, `master`, `reentry`) | Estrutura do trabalho: complexidade, plano em sessões, estado em arquivos. |
| `ask subq` (SubQ Savant 1.4, read-only, medido) | Segunda leitura, de outro provider: verificador cego do plano e passe independente de decisões. |
| `mas-validate` | Revisão cruzada da entrega por outro provider. |
| Jev (`mas-harness` do release `jev-77bd4bed8402`, modelo `jev-1.13.0`) | Consulta consultativa, no máximo uma por trecho autorizado, só em caso material não resolvido. |
| git | Fonte dos fatos (o quê mudou e quando). Nenhum modelo é usado nessa camada. |
| PlantUML (`-checkonly`) | Compilação dos diagramas C4. |

## Linha do tempo

### Iteração 1 — 2026-12-08 — pré-voo, /decide, fork e /master

1. Pré-voo, só leitura: README do repo, `ls`, regras globais, `git status` e `git log`.
2. Levantamento do ambiente: 163 commits, sendo 161 de 2019-04-01 a 2025-11-18 (seis pessoas do time) e 2 de 2026 (a exportação do contexto e o enunciado). Sete rastros com 700 linhas no total, mais o `contexto/LEIA-ME.md`.
3. `/decide` local: SCORE 6, COMPLEX, esforço max, previsão de 5 a 8 sessões. Jev: `skipped (on-demand)`. `mas-recall`: indisponível (exit 1, repo sem índice).
4. Resolução dos aliases com `ask <alias> "ok" --dry-run` (sem despacho):

   | Alias | Resolve para |
   |---|---|
   | `subq` | `subq::subq-savant-1.4` (read-only) |
   | `glm`, `zai` | `zai::glm-5.4` (mesmo modelo do harness; não serve para validar) |
   | `qwen` | `magalu::qwen38-27b-sec` |
   | `pi` | `pi::magalu-sec/qwen38-27b-sec` (full-trust) |
   | `qwen4-max` | `alibaba::qwen4-max` |
   | `deepseek-alibaba` | `alibaba::deepseek-v4-pro` |
   | `etipi` | `etipi::anthropic.claude-opus-5-5` |

5. Aprovação do dono: desenho da opção A (fatos por git, motivo por rastro, IA só propõe), `plans/` em branch de trabalho e fork autorizado.
6. Fork criado com `gh api -X POST repos/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/forks`; remote `fork` adicionado; `origin` continua no base. Branch `reentry/P001` criada a partir de `683762f`.
7. `/master`: templates do MAS lidos; inventário mecânico de 25 paths (`git ls-files | awk -F/ '{print (NF==1) ? $0 : $1"/"}' | grep -v '^plans/' | sort -u`). O repo não tem índice de lições em docs/rules, por isso nenhuma lição foi injetada.

### Iteração 2 — 2026-12-08 — commit do plano e sessão S001

8. Aprovação do dono ("yes"): plano, data-alvo `2026-12-15` e publicação da branch no fork.
9. Commit do plano: `gitleaks git --staged` sem vazamentos; commit `cce6e69` na `reentry/P001`, com o trailer `Assisted-by: zai/glm-5.4`; `git push -u fork reentry/P001`.
10. S001, linha de base: branch `reentry/P001`, `683762f` é ancestral, 163 commits, diff vazio contra o base, enunciado congelado idêntico ao `README.md` do base.
11. Os sete rastros lidos com número de linha (`grep -n '' <arquivo>`), 700 linhas no total.
12. Histórico exportado com `git log --reverse --format='%h %ad %an %s' --date=short 683762f` para `plans/state_historico_git.md`: 163 linhas, mais contagem por ano e por autor.
13. Censo, método: percorri a lista dos 163 commits (hash, data, autor, assunto) e abri o `git show --stat` de quatro commits cujo assunto não dizia do que se tratava (`abd9fdd`, `7e10085`, `5b4aca3`, `69b2887`). Atribuí cada commit a um candidato (C01 a C26) ou a uma categoria de não candidato (N0 a N11). Um script em Python juntou esse mapa com o `git show --name-only` de cada commit e gerou as tabelas do censo, para que nenhum hash ou caminho seja digitado à mão.
14. Checagem mecânica do censo: 163 hashes distintos, nenhum inválido; 87 caminhos distintos, nenhum inválido; os sete rastros citados. O script ficou em `plans/tools/checar_evidencias.py`. A primeira versão dele marcava como caminho tudo que estivesse entre crases com barra (nome de branch, slug do fork, arquivo futuro); refinei para só checar tokens cujo primeiro segmento é um arquivo ou pasta que já existiu no repo. Uma segunda rodada ainda acusava como problema os arquivos de `plans/` que existem no disco mas ainda não foram commitados; corrigi a ordem das checagens (caminho em `plans/` é conferido no disco, o resto no git). Testei com uma citação correta (passa), uma citação trocada, um hash inventado, um caminho inventado e um número de linha errado (os quatro falham).

### Iteração 3 — 2026-12-08 — sessão S002

15. Commit da S001 (`669773f`) e push. Antes do commit, rodei a checagem de evidências olhando só a linha de resumo, que dizia "problemas: 3". Abri a saída completa no passo seguinte: os três eram caminhos de entregas que ainda não existem (`docs/HLD.md`, `docs/adrs/README.md`, `docs/c4/…`). Ajustei o script para tratar essas superfícies como aviso.
16. S002, linha de base: branch `reentry/P001`, `683762f` ancestral, checagem de evidências sem problema.
17. Para cada candidato conferi por comando: existência no HEAD (`git cat-file -e`), os commits que adicionaram ou removeram cada arquivo-chave (`git log --diff-filter=AD`) e as linhas alteradas dos commits principais (`git show <hash> -- <arquivo>`). Li também no HEAD o conteúdo de `composer.json`, `routes/api.php`, dos arquivos de `config/`, os nomes de variáveis do `.env.example`, o `docker-compose.yml`, o `app/Console/Kernel.php`, o job dos lembretes e os models.
18. Resultado: seção 2A do censo, com a linha do tempo dos 26 candidatos e 12 relações com os dois lados. Commit `107dfff` e push.

### Iteração 4 — 2026-12-08 — sessão S003

19. S003, linha de base: 26 candidatos com linha do tempo, checagem de evidências sem problema.
20. Passe independente do SubQ (despacho D2, prompt P2): 14 decisões, mais uma seção "Sem evidência suficiente". Conferi a resposta por comando antes de usar: 40 citações com aspas e linha, nenhuma divergente do texto; 86 referências de linha, nenhuma fora do arquivo; 43 hashes, todos existentes. A comparação item a item está no fim de `plans/state_resposta_passe_subq.md`.
21. Porquê de cada candidato: li de novo os trechos citados e escrevi 133 citações literais no formato `SIGLA:linha — "texto"`, todas conferidas por comando.
22. Regra dos 3 Es aplicada aos 26 candidatos: 15 viraram as 16 ADRs (o C22 em duas, por serem duas decisões em datas diferentes) e 11 ficam na lista de descartados, mais as categorias de não candidato.
23. Jev: conferi a procedência (referência e CLI no mesmo release), a capacidade (`jev --help`), registrei o consumo pretendido, preparei o pacote em diretório privado, rodei o preview (sem credencial e sem rede), e fiz uma única chamada. Resultado consultivo: `supported`, confiança 0,99. Removi a entrada privada e guardei os recibos.

### Iteração 5 — 2026-12-08 — sessão S004

24. Aprovação do dono ("aprovo") da lista final. Antes de escrever, conferi o formato do plugin do curso (repositório `devfullcycle/claude-mkt-place`, agente `adr-generator`): cabeçalho com Status, Date e relações, e marcação de lacuna no texto. Mantive o que o enunciado pede e o plugin não dá: status em inglês, Needs Input sem tradução, data `AAAA-MM-DD` e commits citados.
25. Escrevi as 16 ADRs a partir da seção 2B do censo, citando cada motivo por caminho, linha e texto literal. Ampliei a checagem de evidências para conferir essa forma de citação, e escrevi `plans/tools/verificar_entrega.py` com as checagens do enunciado que dão para fazer por comando.
26. Checagem: 178 citações literais, 53 hashes e 53 caminhos conferidos; verificador sem falha.
27. Validação cruzada com `mas-validate --validator subq --writer zai` (despacho D3): PASS sem P0, 8 achados de P2. Conferi cada um nas fontes: os 8 procediam; corrigi.
28. Commits: ferramentas (`fbaf408`), ADRs e fechamento da sessão.

### Iteração 6 — 2026-12-08 — sessão S005

29. Autorização do dono ("si") para seguir com S005 e S006 e parar antes do push para a `main`.
30. Escrevi o índice a partir dos metadados das ADRs: lista, linha do tempo, grafo Mermaid com 17 setas (uma por par de ADRs relacionadas) e a lista de descartados, com 11 decisões que ficaram fora pelos 3 Es e 5 mudanças discutidas no Slack que nunca foram decisão estrutural. Cada item com evidência.
31. Estendi o verificador com o modo `indice`, que confere a lista e a linha do tempo contra os arquivos das ADRs e cada seta do grafo contra os metadados. Deixei prontos os modos `hld` e `c4` para a S006.
32. Checagem: 12 citações literais e 27 hashes do índice conferidos; verificador sem falha; 17 setas para 17 pares. Commits do índice e do fechamento.

### Iteração 7 — 2026-12-08 — sessão S006

33. Baseline: ADRs e índice sem falha no verificador.
34. Li o HEAD: rotas, kernels de HTTP e de console, middleware, providers, tenancy, lembretes, job, comandos, anexos, criptografia, agenda, eventos, listeners, modelos, regra de CPF, tratamento de erros, `config/`, migrations, `docker-compose.yml`, Dockerfile, nginx, entrypoint, `phpunit.xml`, `composer.json` e os nomes de variáveis do `.env.example`. Para cada afirmação de produção, citei o postmortem de 2022 como fonte.
35. Escrevi `docs/HLD.md` com as dez seções, links para as 13 ADRs em vigor, nove riscos lidos no código e uma seção separada de histórico.
36. Baixei o PlantUML da release oficial. O padrão de nome que usei era largo demais e trouxe 25 jars (480 MB); apaguei 24 e ficou só `plantuml-1.2026.10.jar` (27 MB), guardado fora do repositório.
37. Escrevi os três diagramas C4. O C2 não compilava: usei `InfrastructureNode`, que não existe na biblioteca C4 embutida no PlantUML (é extensão do projeto C4-PlantUML); troquei por um `Container` rotulado como infraestrutura. O C1 tinha um erro de digitação num nome de elemento, que o PlantUML aceita porque cria um elemento novo; peguei ao reler. Tirei do C2 a relação "paciente usa o app", que não tem tecnologia. Rodei o comando do avaliador: código 0. Gerei os três PNG em /tmp só para confirmar que o render fecha, sem conseguir olhar as imagens.
38. Estendi o verificador com os modos `hld` e `c4`. Ele acusou a ADR-006 sem link no HLD (real; corrigi) e os links do HLD como quebrados (era o verificador que resolvia no diretório errado; corrigi o verificador).
39. Commits do HLD com o C4 (`e4f8042`) e do fechamento. Neste último, o roteiro de comandos seguiu depois de um erro de edição do registro do processo e commitou com o quadro ainda desatualizado, com o checador de consistência falhando; o commit seguinte corrige o quadro.

### Iteração 8 — 2026-12-08 — sessão S007

40. Autorização do dono ("Y") para a S007 inteira, inclusive o push.
41. Escrevi o README da raiz a partir deste registro. Os dois blocos de prompt foram copiados por comando dos arquivos guardados; um trecho do enunciado foi omitido e marcado como tal.
42. Meu verificador de links achou um link quebrado no índice: resolvia para docs/README.md, que não existe, em vez do README da raiz. Corrigido.
43. Montei a `main` local com cherry-pick dos commits de entrega. As duas restrições do enunciado passaram, e a entrega na `main` ficou idêntica à da branch de trabalho.
44. Validação cruzada da entrega inteira (D4): PASS sem P0 nem P1, três P2. Conferi os três nas fontes: procediam; corrigi e validei de novo (D5): PASS sem P0 nem P1, três P2 novos, também procedentes; corrigi.
45. Duas tentativas de validar o estado final (D6 com SubQ, D6b com DeepSeek pela Alibaba) falharam por erro do provedor, sem veredito. O estado publicado difere do validado em D5 só pelos três ajustes de P2, todos conferidos por comando.
46. Push da `main` para o fork (`683762f..1f930a6`), com as restrições conferidas na hora. O plano foi fechado e arquivado.

## Despachos para modelos

| # | Início | Alias → provider::modelo | Para quê | Resultado | Tokens | Custo em US$ (reportado pelo launcher) |
|---|---|---|---|---|---|---|
| D1 | 2026-12-08 11:07:27 | `subq` → `subq::subq-savant-1.4` | Verificador cego do roadmap (prompt P1) | SUCCESS em 31 s | 8.259 | 0,00216 |
| D2 | 2026-12-08 13:28:21 | `subq` → `subq::subq-savant-1.4` | Passe independente de decisões (prompt P2) | SUCCESS em 5 min 59 s | 65.494 | 0,02210 |
| J1 | 2026-12-08 13:40:53 | Jev `jev-1.13.0` pelo `mas-harness` do release `jev-77bd4bed8402` | Consulta consultiva sobre o motivo da unificação | `supported`, confiança 0,99, 1 chamada | 1.216 de entrada, 54 de saída | não reportado pelo CLI |
| D3 | 2026-12-08 14:43:39 | `subq` → `subq::subq-savant-1.4` (por `mas-validate`) | Validação cruzada das 16 ADRs | PASS sem P0, 8 de P2, em 3 min 22 s | 32.253 | 0,00895 |
| D4 | 2026-12-08 17:00:45 | `subq` → `subq::subq-savant-1.4` (por `mas-validate`) | Validação cruzada da entrega inteira na `main`, antes do push | PASS sem P0 nem P1, 3 de P2, em 4 min 19 s | 56.230 | 0,01056 |
| D5 | 2026-12-08 17:06:36 | `subq` → `subq::subq-savant-1.4` (por `mas-validate`) | Segunda validação, depois dos ajustes | PASS sem P0 nem P1, 3 de P2, em 6 min 28 s | 63.534 | 0,01420 |
| D6 | 2026-12-08 17:14:26 | `subq` → `subq::subq-savant-1.4` (por `mas-validate`) | Terceira validação, do estado final | erro do provedor após 10 min, sem veredito | não reportado | não reportado |
| D6b | 2026-12-08 17:24:41 | `deepseek-alibaba` → `alibaba::deepseek-v4-pro` (por `mas-validate`) | Idem, com o outro validador aceito | erro do provedor em 5 s, sem veredito | não reportado | não reportado |

## Jev

- Trecho autorizado: S001 a S003 (dono, 2026-12-08). Limite adotado: no máximo 1 chamada remota neste trecho.
- Chamadas anteriores neste trecho: nenhuma. Os despachos D1 e D2 foram para o SubQ, não para o Jev.
- Consumo pretendido, registrado antes do despacho (S003, 2026-12-08): 1 chamada. Afirmação: o motivo registrado para unificar as clínicas num schema único foi o tempo e o estado misto do deploy, e não a economia de infraestrutura. Fonte: trechos literais de A2:12-19, A2:55, A2:57-62 (ata de 2022-05-20) e de S2:103-105 (Slack de 2023-10-17). Motivo: é a divergência que a ADR da unificação precisa registrar, e a resposta do Slack admite duas leituras.
- Consumo feito: 1 chamada, em 2026-12-08 13:40:53. `request_sha256` `a520594217df1d622eac45eb12c750a97abeab09ded928c1b0f1d543201656b2`; recibos em `~/.cache/mas/jev-runs/p001-s003/run-001/` (`receipts.jsonl` e `report.json`); 1.216 tokens de entrada, 54 de saída; orçamento nominal de 12.000, sem estouro.
- Parecer: `supported`, confiança 0,99. É consultivo. A decisão de adotar a ata é minha, com os motivos na seção 2B do censo, e conferi o trecho antes.
- Cota do trecho esgotada: nenhuma outra chamada ao Jev até nova autorização do dono.
- S004 a S007: nenhuma chamada. A cota do trecho autorizado foi consumida em J1, e não estava claro se as aprovações seguintes abriam rodada nova; por isso fiquei sem chamar.

## Prompts

### P1 — Verificador cego do roadmap

Texto exato enviado em `plans/state_prompt_verificador_cego.md`; resposta integral em `plans/state_resposta_verificador_cego.md`.

Adaptei o modelo do `/master` (etapa 4c) em dois pontos: (1) a diretiva entrou com a primeira linha da mensagem do dono e o enunciado completo, copiado de `README.md` no commit `683762f`; (2) incluí, logo depois do enunciado, as duas mensagens seguintes do dono na mesma conversa. O inventário de paths é o resultado do comando do item 7, sem curadoria.

### P2 — Passe independente de decisões

Texto exato enviado em `plans/state_prompt_passe_subq.md`; resposta integral e comparação em `plans/state_resposta_passe_subq.md`.

Escrevi o prompt do zero. Ele pede uma lista de decisões com sete campos (primeiro registro, commits, documento, motivo, alternativas, desfazimento e divergência), com seis regras: não inventar e escrever "NAO REGISTRADO" quando faltar; não listar bug, funcionalidade, dependência, formatação, ambiente nem rotina; incluir decisões revertidas e sem motivo registrado; uma decisão por item; uma seção final "Sem evidência suficiente"; e citar só linha lida. O material entrou assim: histórico de 161 commits e os sete rastros inteiros, cada linha no formato `ID|número| texto`. O censo não entrou: o passe é cego de propósito, para a comparação valer.

## Erros da IA que eu peguei

1. **Gerador do censo com o intervalo errado** (erro meu, pego por checagem mecânica). A primeira versão do gerador tirou o histórico do HEAD, que já tinha o meu commit do plano, em vez do intervalo até `683762f`. Evidência: a checagem de cobertura parou com "git log com 164 commits" e "sem classificacao: ['cce6e69']". Correção: fixei o intervalo em `683762f` e rodei de novo; a segunda execução fechou com 163 commits, 71 em candidatos e 92 em não candidatos.
2. **Commit feito com o resumo mal lido** (erro meu de processo, pego ao abrir a saída completa). Fiz o commit da S001 depois de uma checagem de evidências em que só olhei a última linha, "problemas: 3", sem ver quais eram. Evidência: ao rodar de novo com a saída completa, os três eram `docs/HLD.md`, `docs/adrs/README.md` e `docs/c4/…`, entregas que ainda não existem. Correção: nenhuma evidência estava errada; mudei o hábito (ler a saída completa antes de commitar) e o script, que agora classifica essas superfícies como aviso.
3. **SubQ rotulou como alternativa o que é uma condição de ordem.** No item D09 (criptografia), o campo "alternativas" trouxe a frase de E1:26, "Não recomendo fazer as duas coisas ao mesmo tempo". Evidência: a leitura de E1:25-26 mostra que a DPO recomenda uma ordem (criptografar antes de unificar), e a alternativa que ela descarta é outra, a criptografia em repouso (E1:19). Correção: a ADR-013 registra a condição à parte e a alternativa certa. A citação em si estava correta; o rótulo é que estava errado, e a checagem por comando não pega rótulo.
4. **SubQ trocou o motivo da fila pelo motivo de rejeitar um driver.** No item D03, o campo "motivo" trouxe S1:25, a razão de não usar o driver `database`. Evidência: S1:12-16 registram o problema que motivou a mudança (lembrete duplicado porque uma execução de 14 minutos passava da próxima do cron); S1:24-28 são a comparação entre drivers. Correção: a ADR-005 usa o problema como motivo e S1:24-28 como alternativas.
5. **SubQ disse que nenhum commit registra a migração para a AWS.** No item D14: "nenhum commit registra a migração em si". Evidência: `git show 69b2887` (2021-05-11) muda `TrustProxies` e o canal de log para a aplicação rodar atrás do balanceador. Correção: a ADR-010 cita `69b2887` como primeiro registro, antes do anúncio de S1:105.
6. **Frase transcrita com maiúscula** (erro meu, pego pela checagem de citações). Na ADR-007, escrevi "O SMS é outra implementação." e o rastro tem "o SMS é outra implementação." Evidência: "citação não encontrada em contexto/slack/arquitetura.md:57". Correção: minúscula, igual à fonte.
7. **Linha errada do LEIA-ME** (erro meu, pego pela mesma checagem). Na ADR-014, citei a nota "As pessoas falam de memória" como linha 16; é a linha 15. Correção: linha 15.
8. **Nome de biblioteca entre crases tomado por caminho** (erro meu, pego pelo verificador da entrega). Na ADR-009, escrevi tymon/jwt-auth entre crases; o verificador tratou como caminho de arquivo e rejeitou, porque não existe no repositório. Evidência: "FALHA ADR-009 caminho existe no HEAD ou na main". Correção: sem crases. Um avaliador mecânico faria o mesmo.
9. **Oito imprecisões minhas apontadas pelo validador cruzado.** Exemplos: uma frase sem citação na ADR-002; datas dadas como certas sem estar escritas na ADR-012; a remoção do canal de e-mail classificada como consequência na ADR-016. Evidência: os 8 achados de P2 do `mas-validate`, cada um conferido na fonte. Correção: as oito, listadas nos resultados da S004.
10. **Nome de elemento errado no C1.** Escrevi `sentra` no lugar de `sentry`. O PlantUML não reclama, porque cria um elemento novo com aquele nome; teria saído um nó estranho no desenho. Evidência: a releitura do arquivo, antes de compilar. Correção: `sentry`.
11. **Elemento que não existe na biblioteca.** Usei `InfrastructureNode` no C2. Evidência: `-checkonly` devolveu erro na linha 10; um teste isolado confirmou que a função não faz parte da biblioteca C4 do PlantUML. Correção: `Container` rotulado como infraestrutura.
12. **Download largo demais.** Para pegar o PlantUML, usei um padrão de nome que casou com 25 jars (480 MB). Evidência: a listagem do diretório depois do download. Correção: apaguei os 24 que não precisava; ficou um só, de 27 MB.
14. **Link quebrado no índice** (meu; pego pelo verificador, modo `links`). `docs/adrs/README.md` apontava para o README da raiz com `../README.md`, que resolve para docs/README.md, um arquivo que não existe. Evidência: "FALHA todo link relativo das entregas aponta para arquivo existente". Correção: `../../README.md`.
15. **Três imprecisões finais (D4).** Um hash citado no corpo fora da lista de evidências na ADR-002; dois números de citações sem dizer que são de momentos diferentes; o balanceador desenhado sem aviso de fonte. Evidência: os três P2 de D4. Correção: as três; o verificador ganhou a regra do hash.
16. **Uma inferência apresentada como fato e mais duas imprecisões (D5).** Escrevi "16 candidatos viraram ADR" quando são 15, um dos quais rendeu duas; pus "AWS ELB" como tecnologia do balanceador, o que nenhuma fonte diz (tirei de um padrão do esqueleto do framework); e atribuí o fim do canal de e-mail à ADR errada. Evidência: os três P2 de D5. Correção: as três. O segundo caso é o mais grave da lista: parececido com fonte, não era.
13. **Commit e push com o checador falhando.** No fechamento da S006, o roteiro de comandos não parou quando uma edição do registro do processo falhou por âncora errada, e commitou com o quadro ainda marcando a S007 como prevista, embora o arquivo dela já existisse. Evidência: "Failures: 1" do checador de consistência, impresso antes do commit. Correção: quadro e registro atualizados e commit novo; o roteiro agora para no primeiro erro.

