# P001 — Resposta do verificador cego (saída integral do launcher)

Resposta do `subq::subq-savant-1.4` ao prompt P1, como o launcher `ask` devolveu. Evidência completa, lida do arquivo de transbordo do launcher.

`````
## Escopo executável re-derivado

A diretiva exige uma entrega documental no fork público do repositório base, na branch `main`, sem alterar código, configuração, testes ou rastros. O trabalho executável é:

### Entregáveis concretos

1. **Fork público e histórico preservado**
   - Fork do repositório base, clonado completo.
   - Commits novos por cima do histórico base, sem rebase, squash ou force push sobre ele.
   - Todo hash citado deve existir no fork.

2. **ADRs reconstruídas em `docs/adrs/`**
   - Entre 8 e 16 arquivos `ADR-NNN-titulo-em-kebab-case.md`, diretamente na pasta.
   - Numeração desde `001`, sem buracos, em ordem cronológica das decisões registradas.
   - Formato MADR, uma única decisão por ADR.
   - Metadados com status do curso e data `AAAA-MM-DD`, sustentada por commit ou rastro citado.
   - Seções de contexto, opções consideradas, decisão e consequências positivas e negativas.
   - Evidências mínimas: ao menos um hash de commit e um caminho de arquivo; rastros quando existirem.
   - Relações com outras ADRs quando sustentadas: `supersedes`, `superseded by`, `amends`, `amended by`, `depends on`, `relates to`, com link.
   - `Needs Input` onde as fontes não respondem ao porquê ou às alternativas.
   - Registro explícito de divergência entre fontes e justificativa da fonte adotada.
   - Cobertura de pelo menos 8 decisões da lista interna do avaliador.
   - Nenhuma ADR para caso que os critérios do curso classificam como não sendo matéria de ADR.

3. **Índice em `docs/adrs/README.md`**
   - Lista completa das ADRs com número, título, status, data e link.
   - Linha do tempo.
   - Diagrama Mermaid renderizável no GitHub, coerente com as relações dos metadados: toda relação declarada aparece no diagrama e nenhuma seta do diagrama existe sem relação nos metadados.
   - Lista de pelo menos 4 candidatos avaliados e descartados, cada um com evidência e justificativa pela regra dos 3 Es.

4. **HLD do estado atual em `docs/HLD.md`**
   - Retrato do HEAD, conferido no código.
   - Seções: objetivo técnico, arquitetura geral, componentes, fluxo de requisição, modelo de dados, interfaces públicas, escalabilidade, segurança, observabilidade e riscos.
   - Links para as ADRs vigentes das escolhas descritas.
   - Nenhum mecanismo, componente ou tecnologia extinta apresentado como atual; nenhum container atual omitido.

5. **C4 do estado atual em `docs/c4/`**
   - Um arquivo PlantUML por nível: C1, C2 e C3, com o nível no nome.
   - Uso da biblioteca C4 do PlantUML.
   - C1 com pessoas e sistemas externos atuais.
   - C2 com todos os containers atuais e tecnologia/protocolo em cada relação.
   - C3 com componentes do container da aplicação.
   - Os três arquivos devem compilar com `-checkonly`.
   - Nenhum elemento extinto em nenhum nível.

6. **README raiz substituído**
   - Ferramentas de IA usadas e papel de cada uma.
   - Organização da investigação e ordem de produção.
   - Pelo menos 2 prompts próprios ou adaptados, em blocos de código.
   - Pelo menos 2 erros concretos da IA, com evidência que os denunciou e correção feita.
   - Mapa da entrega e ordem sugerida de leitura.
   - Pode manter link para o enunciado original.

### Superfícies tocadas

Permitidas:
- `docs/adrs/` — ADRs, índice e artefatos intermediários permitidos.
- `docs/HLD.md`.
- `docs/c4/`.
- `README.md`.
- Histórico git do fork, apenas por commits adicionais sobre o base.
- Branch `main` do fork público.

Proibidas:
- `app/`, `bootstrap/`, `config/`, `database/`, `routes/`, `resources/`, `tests/`, `public/`, `storage/`, `lang/`.
- `composer.json`, `composer.lock`, `phpunit.xml`, `pint.json`, `artisan`, `.env.example`, `docker-compose.yml`, `docker/`.
- `contexto/`, `docs/ARQUITETURA.md`, `docs/postmortems/` e qualquer rastro.
- Correção de bugs, refatoração ou alteração de configuração.
- PRD, RFC, FDD, LLD, C4 nível 4, engineering guidelines e mecanismos de atualização automática da documentação.

### Riscos principais

- **Clone raso:** perde o histórico e inviabiliza a verificação de hashes, caminhos e datas.
- **Evidência inventada ou inexistente:** hash que não existe no fork ou caminho que nunca existiu na `main` reprova o critério de evidências.
- **Data fora da janela da decisão:** data sem commit/rastro correspondente ou fora do intervalo entre primeiro registro e último commit que implementa a decisão.
- **Agrupamento ou desdobramento indevido:** uma ADR com duas decisões conta como uma só; decisões separadas artificialmente também distorcem cobertura e numeração.
- **ADR para caso que não pede ADR:** reprova o critério específico, mesmo com texto correto.
- **Relações incompletas:** substituição ou emenda registrada só em uma das ADRs, ou ADR substituída sem status `Superseded`.
- **Uso de plausibilidade no lugar de fonte:** razões, alternativas ou consequências inventadas em vez de `Needs Input`.
- **Divergência não registrada:** fontes discordam e a ADR adota uma delas sem explicitar a divergência e a justificativa.
- **Mermaid incoerente:** setas a mais ou a menos em relação aos metadados.
- **HLD ou C4 desatualizados:** retratar o passado como presente, omitir container atual ou incluir elemento extinto.
- **C4 que não compila:** inclusão incorreta da biblioteca C4, sintaxe inválida ou verificação tardia.
- **README incompleto:** faltar prompts, erros concretos da IA ou mapa de leitura.
- **Alteração fora das superfícies permitidas:** o diff contra o base deve ficar restrito a `docs/adrs`, `docs/HLD.md`, `docs/c4` e `README.md`.
- **Histórico adulterado:** rebase, squash ou force push sobre o base quebra o critério de ancestralidade.
- **Plugins usados como verdade:** o gerador de ADRs pode traduzir status, alterar `Needs Input`, usar outro formato de data e não citar commits; o gerador de C4 pode pressupor um FDD inexistente.
- **Escopo indevido:** produzir PRD, RFC, FDD, LLD, C4 nível 4, guidelines ou mecanismos automatizados, ou “corrigir” fontes em vez de registrar problemas no HLD/ADR.`````
