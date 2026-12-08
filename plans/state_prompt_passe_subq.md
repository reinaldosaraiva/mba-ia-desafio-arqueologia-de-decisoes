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

## HISTÓRICO DE COMMITS (hash data autor assunto)

c5c258b 2019-04-01 Rafael Lima projeto inicial (laravel 5.8)
92b00f0 2019-04-01 Rafael Lima remove frontend do skeleton, vamos de blade puro
9657955 2019-04-03 Rafael Lima config pt-br e timezone de sp
5a498bb 2019-04-04 Juliana Prado layout base do painel
4cef92a 2019-04-08 Rafael Lima login do painel
8859caf 2019-04-10 Juliana Prado cadastro de profissionais e servicos
97b8ad5 2019-04-12 Juliana Prado disponibilidade dos profissinais
f29ed12 2019-04-16 Rafael Lima pacientes: cadastro e listagem
fb963ec 2019-04-18 Juliana Prado agenda do dia (wip)
0c9512e 2019-04-23 Juliana Prado agenda do dia funcionando + criar agendamento
d747518 2019-04-25 Rafael Lima php-cs-fixer no projeto
a465cf8 2019-04-30 Juliana Prado mudar status do agendamento
3b304c1 2019-05-06 Rafael Lima wip tenancy
7a4da6a 2019-05-08 Rafael Lima schema por clinica: migrations da clinica separadas e search_path no middleware
797ec44 2019-05-10 Rafael Lima comando tenants:migrate
a9fcba1 2019-05-14 Juliana Prado ajustes na agenda pra funcionar com o schema da clinica
47031f4 2019-05-17 Rafael Lima comando pra criar clinica nova (tenants:criar)
04b0814 2019-05-22 Juliana Prado testes basicos da agenda
594b7f2 2019-05-28 Juliana Prado bloqueios de agenda (ferias, folga)
2187466 2019-06-04 Rafael Lima lembrete de consulta por email
33e9bfb 2019-06-07 Juliana Prado upload de anexos no agendamento
bb17563 2019-06-11 Juliana Prado corrige validacao do horario de fim
fd9a487 2019-06-14 Rafael Lima documentação da arquitetura
e97c959 2019-06-19 Juliana Prado seed pra desenvolvimento
48fa4b5 2019-06-25 Rafael Lima script de deploy na vps
d35a471 2019-06-28 Juliana Prado ajustes de layout na agenda
dd800dc 2019-07-03 Rafael Lima atualiza doc de arquitetura
4115d91 2019-07-05 Juliana Prado nao mandar lembrete pra agendamento cancelado
d8f40fb 2019-07-15 Juliana Prado ficha do paciente com historico de consultas
ec48c0a 2019-07-24 Rafael Lima readme com setup local
9f1bc34 2019-08-06 Juliana Prado filtro por profissional na agenda
abd9fdd 2019-08-20 Rafael Lima log diario
2bc64ae 2019-09-10 Rafael Lima sentry
136dc02 2019-09-18 Juliana Prado testes do comando de lembrete
21df2bb 2019-10-02 Juliana Prado confirmacao antes de cancelar
20ed8e7 2019-10-16 Juliana Prado feriados bloqueiam a agenda
6d40f5d 2019-11-05 Rafael Lima tenants:migrate mostra progresso
a0379fe 2019-11-20 Juliana Prado corigindo paginacao de pacientes
5f57d55 2019-12-10 Rafael Lima upgrade pro laravel 6 + php 7.4
607f9c8 2019-12-12 Juliana Prado ajustes depois do upgrade (helpers de string)
9a30a65 2020-01-15 Juliana Prado feriados de 2020
3d4d4ac 2020-02-04 Marcos Teixeira atualiza readme do setup
e4cf1d5 2020-02-12 Marcos Teixeira redis e worker no docker-compose
2fb26b9 2020-02-13 Marcos Teixeira job de envio do lembrete
d79772d 2020-02-17 Marcos Teixeira lembretes:enviar vira lembretes:enfileirar
6252025 2020-02-19 Marcos Teixeira tabela de failed jobs
8142e75 2020-02-27 Juliana Prado evita lembrete duplicado na fila
850b301 2020-03-10 Rafael Lima interface de canal pros lembretes
8aad430 2020-03-12 Marcos Teixeira canal de sms (twilio)
ecca671 2020-03-16 Marcos Teixeira config dos lembretes no env
e28ebbc 2020-03-24 Juliana Prado teleconsulta: link no agendamento
f6926c7 2020-03-26 Juliana Prado mostra link da teleconsulta na agenda
b753a26 2020-04-02 Marcos Teixeira link da teleconsulta no lembrete
81630eb 2020-04-15 Juliana Prado busca de pacientes por nome
4c4d6a8 2020-05-06 Marcos Teixeira testes dos canais de lembrete
8b34128 2020-05-20 Juliana Prado bloqueio de varios dias de uma vez
eb3dad3 2020-06-10 Rafael Lima atualiza dependencias
8e6ba6a 2020-07-08 Marcos Teixeira canal log pros lembretes em dev
7be1f5e 2020-08-12 Juliana Prado navegacao entre dias na agenda wip
873fa9f 2020-08-14 Juliana Prado navegacao entre dias na agenda
13eb367 2020-09-09 Marcos Teixeira corrige telefone sem ddd no sms
fc66a73 2020-10-07 Juliana Prado status faltou e realizado
6bf72e2 2020-11-04 Marcos Teixeira ajustes no layout do painel
827eee1 2020-12-02 Rafael Lima tenants:migrate segue se um schema falhar
2069974 2021-01-12 Rafael Lima chore: upgrade para laravel 8 e php 8.0
110855e 2021-01-14 Juliana Prado fix: seeders e factories no formato do laravel 8
dedbf7d 2021-02-09 Beatriz Nogueira chore: ajusta ambiente local
4381c6b 2021-03-02 Beatriz Nogueira feat(api): instala sanctum
e75f608 2021-03-04 Beatriz Nogueira feat(api): login do paciente por token
c1f87bc 2021-03-09 Beatriz Nogueira feat(api): horários livres do profissional
5d1b376 2021-03-11 Beatriz Nogueira feat(api): agendamentos do paciente
b267361 2021-03-17 Beatriz Nogueira feat(api): cancelamento pelo app
4f09b9c 2021-03-23 Beatriz Nogueira test(api): endpoints da v1
7be0a67 2021-04-06 Marcos Teixeira fix(api): retorna 409 quando o horário já foi ocupado
7e10085 2021-04-20 Juliana Prado feat: senha do app na ficha do paciente
69b2887 2021-05-11 Rafael Lima chore: configuração para rodar atrás do load balancer
cad4e26 2021-06-08 Thiago Fonseca chore: remove script de deploy da vps
d93c79b 2021-06-15 Thiago Fonseca feat(infra): scheduler em contêiner próprio
3f8c39d 2021-06-22 Thiago Fonseca feat: rota de health check
1cd87ff 2021-07-13 Beatriz Nogueira feat(api): paginação na lista de agendamentos
72295a3 2021-08-10 Thiago Fonseca feat: disco s3 e serviço s3 local no compose
1eec607 2021-08-11 Juliana Prado feat: anexos no s3 com url temporária
220dd2e 2021-08-12 Thiago Fonseca chore: comando para migrar anexos locais para o s3
4e96d46 2021-08-17 Thiago Fonseca feat: sessões no redis
6ac7756 2021-08-24 Juliana Prado fix: content-type dos anexos
e1f518b 2021-09-14 Marcos Teixeira test: anexos com storage fake
5da94bb 2021-10-05 Beatriz Nogueira feat(api): dados do profissional e do serviço no agendamento
9a0c509 2021-11-09 Juliana Prado feat: cor por status na agenda
70b1928 2021-12-07 Marcos Teixeira chore: atualiza dependências
ea99585 2022-01-18 Thiago Fonseca chore(infra): postgres 13 no compose
3c1ddda 2022-02-15 Marcos Teixeira fix: valida dígitos do cpf no cadastro
a00525b 2022-03-15 Beatriz Nogueira fix(api): horários livres respeitam o fuso da clínica
bc6e413 2022-04-11 Beatriz Nogueira feat: convênio no agendamento
a3612e0 2022-04-14 Thiago Fonseca docs: postmortem do deploy de 12/04
d2bbdab 2022-04-20 Juliana Prado chore: tenants:migrate registra no log o tempo de cada schema
1be1d22 2022-05-10 Rafael Lima feat: criptografia de cpf e notas clínicas
98ff77d 2022-05-12 Juliana Prado feat: busca de paciente por cpf com hash
1896d92 2022-05-17 Rafael Lima chore: comando para criptografar dados existentes
0b019de 2022-05-24 Marcos Teixeira test: criptografia de campos e busca por cpf
396964c 2022-06-07 Rafael Lima feat: escopo global de tenant nos models
e75b0d0 2022-06-08 Rafael Lima feat: middleware IdentificarTenant
08fab1a 2022-06-09 Marcos Teixeira feat: tabelas da clínica no schema public com tenant_id
f60eb60 2022-06-14 Rafael Lima chore: comando para copiar os dados dos schemas
f61f605 2022-06-21 Marcos Teixeira test: isolamento entre clínicas
827b1b7 2022-06-28 Rafael Lima refactor: remove schema por clínica
9356b12 2022-07-12 Beatriz Nogueira fix(api): tenant identificado pelo dono do token
d7a7363 2022-08-09 Thiago Fonseca chore: remove comandos de migração já executados
9cae2ef 2022-09-13 Rafael Lima chore: upgrade para laravel 9 e php 8.1
d83fcc2 2022-09-15 Thiago Fonseca fix: ajustes para o flysystem 3
8aad4ed 2022-10-04 Marcos Teixeira feat: evento de mudança de status do agendamento
9c5c3ab 2022-10-06 Marcos Teixeira feat: listener registra mudanças de status no log
81c9949 2022-11-08 Juliana Prado fix: lembretes saindo 3h adiantados
0ff7246 2022-11-22 Beatriz Nogueira fix(api): horários livres respeitam bloqueios
30f1859 2022-12-06 Marcos Teixeira chore: atualiza dependências
d179407 2023-01-10 Marcos Teixeira chore: troca php-cs-fixer pelo pint
97ab0bf 2023-01-10 Marcos Teixeira style: aplica o pint em todo o código
70931e1 2023-02-07 Beatriz Nogueira fix(api): horários livres ignoram agendamentos cancelados
6ed6dce 2023-03-14 Juliana Prado feat: resumo do dia no topo da agenda
3962b4f 2023-04-11 Thiago Fonseca chore(infra): redis 7 e postgres 15
a08461f 2023-05-16 Marcos Teixeira feat: busca de pacientes com scout (poc)
0494bd3 2023-05-16 Thiago Fonseca chore: meilisearch no compose
8629f57 2023-05-18 Marcos Teixeira feat: indexa pacientes no meilisearch
a9de541 2023-06-06 Marcos Teixeira Revert "feat: indexa pacientes no meilisearch"
307e564 2023-06-06 Marcos Teixeira Revert "chore: meilisearch no compose"
c99efbb 2023-06-06 Marcos Teixeira Revert "feat: busca de pacientes com scout (poc)"
40d1dc9 2023-07-11 Rafael Lima chore: upgrade para laravel 10 e php 8.2
9e96e89 2023-07-13 Beatriz Nogueira fix: tipos de retorno depois do upgrade
7af58ab 2023-08-08 Juliana Prado feat: lista de espera
9a2bd0e 2023-08-10 Juliana Prado feat: tela da lista de espera no painel
174d1ba 2023-09-05 Marcos Teixeira feat: canal de whatsapp pela cloud api
e1dc55f 2023-09-06 Beatriz Nogueira feat: opt-in de whatsapp no cadastro do paciente
16d93d2 2023-09-12 Marcos Teixeira feat: whatsapp como canal principal com fallback para sms
0e38e8f 2023-09-19 Marcos Teixeira test: fallback dos canais de lembrete
92c28b7 2023-10-17 Juliana Prado fix: lista de espera ordenada por data de entrada
3f24942 2023-11-14 Juliana Prado feat: avisa a lista de espera quando um agendamento é cancelado
5b4aca3 2023-12-05 Juliana Prado chore: remove canal de e-mail dos lembretes
09c6423 2024-01-16 Beatriz Nogueira feat(api): reagendamento pelo app
da7e7f6 2024-02-06 Marcos Teixeira feat: comando de relatório de faltas
c9c0c54 2024-02-08 Marcos Teixeira feat: relatório de faltas por profissional
83763e2 2024-03-12 Thiago Fonseca chore: ajusta timeout, tries e backoff dos jobs
6cffc93 2024-04-09 Beatriz Nogueira test(api): reagendamento
c83bd4a 2024-05-14 Rafael Lima chore(infra): postgres 16
9ca4b39 2024-06-11 Rafael Lima chore: remove mailhog do compose
d1d3c8e 2024-08-20 Camila Rocha chore: ajusta .env.example
e5cb391 2024-09-10 Camila Rocha test: middleware de tenant
4e03756 2024-09-24 Thiago Fonseca chore(deps): sentry-laravel 4
c982411 2024-10-08 Beatriz Nogueira fix(api): 404 ao cancelar agendamento de outro paciente
239b90b 2024-11-12 Thiago Fonseca chore(infra): gzip no nginx
db89af8 2024-12-03 Marcos Teixeira fix: relatório de faltas contava cancelados
e3b2252 2025-01-21 Camila Rocha refactor: extrai disponibilidade da agenda para um serviço
a09664a 2025-01-23 Camila Rocha test: serviço de disponibilidade
8cd4f7d 2025-02-18 Beatriz Nogueira refactor(api): horários livres usam o serviço de disponibilidade
eff7ee9 2025-03-11 Thiago Fonseca chore(infra): entrypoint aguarda o postgres e roda migrations
c068e49 2025-04-15 Marcos Teixeira fix: lembrete para agendamento confirmado
d6c4aec 2025-05-13 Camila Rocha chore: seed com datas relativas ao dia
9b91cf8 2025-06-10 Beatriz Nogueira fix(api): rejeita data no passado na busca de horários
23ac85a 2025-07-08 Thiago Fonseca chore(infra): bucket criado na subida do s3 local
034da54 2025-08-12 Marcos Teixeira style: ajustes de layout no painel
dafd64b 2025-09-16 Camila Rocha docs: atualiza readme
5bedfc9 2025-10-14 Thiago Fonseca chore: testes usam o banco horalis_test
989d7cc 2025-11-18 Camila Rocha chore: imagens do compose com tag fixa

## DOCUMENTOS

===== INICIO A1 (contexto/atas/2019-04-02-kickoff-tecnico.md) =====
A1|1| > Export de documento do Google Docs ("Atas 2019 / Kickoff técnico"), gerado em 2026-09-28 por Camila Rocha. O documento original foi escrito pela Juliana Prado no dia da reunião. Comentários laterais não foram exportados.
A1|2| 
A1|3| # Ata: kickoff técnico do Horalis
A1|4| 
A1|5| - **Data:** 2019-04-02 (terça-feira), 14h às 16h10
A1|6| - **Local:** sala de reunião do coworking (Rua Fradique Coutinho)
A1|7| - **Participantes:** Helena Duarte (CEO), Rafael Lima (CTO), Juliana Prado (desenvolvedora)
A1|8| - **Redação:** Juliana Prado
A1|9| 
A1|10| ## Pauta
A1|11| 
A1|12| 1. Objetivo e prazo do MVP
A1|13| 2. Stack e forma de construir o sistema
A1|14| 3. Dados das clínicas e LGPD
A1|15| 4. Divisão de responsabilidades
A1|16| 5. Próximos passos
A1|17| 
A1|18| ## 1. Objetivo e prazo do MVP
A1|19| 
A1|20| Helena apresentou o escopo combinado com as três clínicas parceiras (Clínica Movimento, Odonto Vila Mariana e Clínica Integrar):
A1|21| 
A1|22| - agenda por profissional, com bloqueio de horários;
A1|23| - cadastro de pacientes;
A1|24| - marcação, remarcação e cancelamento pela recepção;
A1|25| - lembrete do atendimento para o paciente por e-mail;
A1|26| - relatório simples de atendimentos do mês.
A1|27| 
A1|28| Prazo: **três meses**, com as clínicas parceiras usando em produção no começo de julho. Helena reforçou que o prazo é inegociável porque a primeira mensalidade das parceiras começa a contar em julho.
A1|29| 
A1|30| Ficaram fora do MVP: app para o paciente, pagamento online, prontuário completo e integração com convênios.
A1|31| 
A1|32| ## 2. Stack e forma de construir o sistema
A1|33| 
A1|34| **Decidido:** um monólito em **PHP com Laravel**, com as telas renderizadas no servidor em **Blade**. Sem front-end separado.
A1|35| 
A1|36| Motivos registrados:
A1|37| 
A1|38| - o time (Rafael e Juliana) domina PHP e Laravel e já entregou projetos assim;
A1|39| - com três meses de prazo, não há espaço para aprender stack nova nem para manter dois projetos (API + front);
A1|40| - as telas do MVP são formulários e listagens, sem necessidade de interface muito dinâmica.
A1|41| 
A1|42| **Alternativa considerada:** back-end em Node com uma SPA em React.
A1|43| **Descartada** porque ninguém do time tem experiência real com essa combinação e o prazo do MVP não comporta a curva de aprendizado. Rafael comentou que pode fazer sentido rever no futuro se houver app ou front mais rico, mas não agora.
A1|44| 
A1|45| Outros pontos de stack:
A1|46| 
A1|47| - Banco: Postgres (o Rafael já deixou configurado)
A1|48| - Hospedagem: uma VPS contratada pelo Rafael; ele cuida do servidor e dos backups.
A1|49| - Envio de e-mail: SMTP do provedor da VPS por enquanto.
A1|50| - Lembretes: comando agendado no cron (detalhes com a Juliana).
A1|51| - Repositório no GitHub, branch `main` protegida, revisão de código entre Rafael e Juliana.
A1|52| 
A1|53| ## 3. Dados das clínicas e LGPD
A1|54| 
A1|55| Helena trouxe a orientação do advogado da empresa (Dr. Otávio, escritório que nos atende desde a abertura do CNPJ). Como o sistema vai guardar dados de saúde de pacientes, que a LGPD trata como dados sensíveis, ele recomendou que os dados de cada clínica fiquem isolados uns dos outros da forma mais forte que for viável, para que um erro de programação não exponha pacientes de uma clínica para outra.
A1|56| 
A1|57| **Decidido:** isolamento por **um schema por clínica** no banco. Cada clínica ganha seu próprio schema (`clinica_<slug>`) com as mesmas tabelas. A aplicação identifica a clínica pelo usuário logado e aponta para o schema certo em cada requisição.
A1|58| 
A1|59| **Alternativa considerada:** banco único com uma coluna `clinica_id` em cada tabela, filtrando por ela nas consultas.
A1|60| **Descartada** pelo risco de vazamento de dados entre clínicas: basta uma consulta sem o filtro para mostrar dados de outra clínica. Com schemas separados, uma consulta esquecida não enxerga outra clínica.
A1|61| 
A1|62| Rafael observou que vai ser preciso um jeito de rodar as migrations em todos os schemas e de criar o schema quando uma clínica nova entrar. Fica com ele.
A1|63| 
A1|64| Helena pediu que o texto de termos de uso e a política de privacidade sejam revisados pelo advogado antes de julho.
A1|65| 
A1|66| ## 4. Divisão de responsabilidades
A1|67| 
A1|68| | Pessoa | Responsabilidade no MVP |
A1|69| |--------|-------------------------|
A1|70| | Rafael Lima | estrutura do projeto, servidor, banco, isolamento por clínica, autenticação |
A1|71| | Juliana Prado | agenda, cadastro de pacientes, marcação e lembretes por e-mail |
A1|72| | Helena Duarte | contato com clínicas parceiras, validação das telas, textos e termos de uso |
A1|73| 
A1|74| Revisão semanal com as clínicas parceiras às sextas, a partir de 26/04, conduzida pela Helena com protótipo navegável.
A1|75| 
A1|76| ## 5. Próximos passos
A1|77| 
A1|78| - [ ] Rafael: criar repositório, projeto Laravel e ambiente na VPS até 05/04.
A1|79| - [ ] Rafael: middleware de identificação da clínica e comando para migrar todos os schemas até 10/05.
A1|80| - [ ] Juliana: rascunho das telas de agenda em Blade até 10/04.
A1|81| - [ ] Juliana: modelo de dados de agenda e paciente até 12/04.
A1|82| - [ ] Helena: lista de campos obrigatórios do cadastro de paciente, validada com as parceiras, até 09/04.
A1|83| - [ ] Helena: agendar conversa com o advogado sobre termos de uso.
A1|84| 
A1|85| Próxima reunião de acompanhamento: terça, 09/04, 14h.
===== FIM A1 =====

===== INICIO A2 (contexto/atas/2022-05-20-reuniao-tenancy.md) =====
A2|1| > Export de página do Notion (espaço "Engenharia", página "Reuniões 2022 / Multi-tenancy"), gerado em 2026-09-28 por Camila Rocha antes do cancelamento da assinatura. Blocos de comentários e menções foram convertidos em texto simples.
A2|2| 
A2|3| # Ata: reunião sobre o modelo de multi-tenancy
A2|4| 
A2|5| - **Data:** 2022-05-20 (sexta-feira), 10h às 12h15
A2|6| - **Formato:** call (Google Meet)
A2|7| - **Participantes:** Rafael Lima, Juliana Prado, Marcos Teixeira, Thiago Fonseca, Beatriz Nogueira
A2|8| - **Redação:** Marcos Teixeira
A2|9| 
A2|10| ## Contexto
A2|11| 
A2|12| Reunião para cumprir a ação "Avaliar o modelo de multi-tenancy (responsável: Rafael)" do postmortem do deploy de 12/04/2022, em que o `tenants:migrate` levou 5h30 para passar pelos 380 schemas e clínicas ficaram com erro 500 enquanto seus schemas não eram migrados.
A2|13| 
A2|14| Rafael lembrou os dois problemas que qualquer opção precisa resolver:
A2|15| 
A2|16| 1. o tempo de migration cresce com o número de clínicas (hoje 380, a previsão comercial é passar de 600 até o fim de 2023);
A2|17| 2. durante o deploy existe um estado misto, com parte das clínicas no schema novo e parte no antigo.
A2|18| 
A2|19| Também foi lido o e-mail da Paula Mendes (DPO) de 03/05/2022, em resposta à consulta sobre unificar os dados das clínicas.
A2|20| 
A2|21| ## Opções avaliadas
A2|22| 
A2|23| ### (a) Manter um schema por clínica, rodando as migrations em paralelo por schema
A2|24| 
A2|25| Juliana apresentou um protótipo: o `tenants:migrate` dispararia um job por schema e vários workers processariam em paralelo. Em teste com cópia do banco, 8 processos em paralelo reduziriam o tempo de 5h30 para algo perto de 50 minutos.
A2|26| 
A2|27| **Descartada.** Só reduz o tempo; não muda a natureza do problema. O tempo continua crescendo com o número de clínicas, o deploy continua tendo estado misto (por menos tempo, mas tem) e o paralelismo é limitado pela carga que o banco aguenta durante o horário de uso. Thiago lembrou que índices em tabelas grandes em paralelo podem derrubar o desempenho para todos.
A2|28| 
A2|29| ### (b) Um banco por clínica
A2|30| 
A2|31| Levantada pelo Thiago por completude.
A2|32| 
A2|33| **Descartada.** Piora o problema de migração (seriam 380 bancos para migrar em vez de 380 schemas, com conexão separada para cada um) e complica bastante o custo e a gestão de conexões: cada instância da aplicação e o worker precisariam abrir conexões para muitos bancos, e o limite de conexões do RDS já é uma preocupação hoje.
A2|34| 
A2|35| ### (c) Schema único com Row Level Security (RLS) do Postgres
A2|36| 
A2|37| Beatriz trouxe a opção: todas as tabelas com coluna de clínica e políticas de RLS no banco filtrando as linhas pela clínica da sessão.
A2|38| 
A2|39| **Descartada**, por dois motivos:
A2|40| 
A2|41| - conflita com o pool de conexões: para a política funcionar, seria preciso setar uma variável de sessão com a clínica a cada request (ou a cada transação) e garantir que ela seja limpa. Com conexões reaproveitadas, existe o risco de uma requisição herdar a variável da anterior e enxergar dados de outra clínica, que é justamente o que queremos evitar. Os jobs do worker teriam o mesmo cuidado;
A2|42| - ninguém do time domina RLS. Erros nas políticas são difíceis de perceber em testes e o time não se sentiu seguro em operar isso em produção agora.
A2|43| 
A2|44| Rafael registrou que a ideia não é ruim em si e pode ser revisitada se o time ganhar experiência, mas não como base da mudança agora.
A2|45| 
A2|46| ### (d) Schema único com coluna `tenant_id` e escopo global na aplicação
A2|47| 
A2|48| Proposta do Rafael e do Marcos:
A2|49| 
A2|50| - todas as tabelas de clínica passam a ter `tenant_id`;
A2|51| - uma trait nos models (`BelongsToTenant`) aplica um escopo global que filtra por `tenant_id` e preenche o campo na criação;
A2|52| - um middleware identifica a clínica do usuário logado (ou do token, na API) e guarda o tenant atual para a requisição; os jobs carregam o `tenant_id` no payload;
A2|53| - o comando `tenants:migrate` deixa de existir; volta a ser `php artisan migrate` normal.
A2|54| 
A2|55| **Escolhida.** A migration passa a rodar uma vez só, independentemente do número de clínicas, e o deploy deixa de ter estado misto: ou a tabela tem a coluna nova para todo mundo, ou não tem para ninguém.
A2|56| 
A2|57| Riscos discutidos:
A2|58| 
A2|59| - uma consulta que fuja do escopo global (SQL cru, `DB::table`, `withoutGlobalScopes`) pode trazer dados de outra clínica. Mitigação: testes de isolamento entre clínicas na suíte de testes e revisão obrigatória de qualquer uso de `withoutGlobalScopes` ou `DB::table`;
A2|60| - a separação física deixa de existir, o que aumenta o peso dos dados sensíveis em texto claro. Mitigação: condição abaixo.
A2|61| 
A2|62| Efeito colateral bem-vindo, citado pelo Thiago: com um schema só, o número de conexões e o volume de metadados caem, e provavelmente dá para usar uma instância de RDS menor depois da migração. **Não foi motivo da escolha**; Rafael pediu para não vender a mudança internamente como economia, porque o motivo é o deploy.
A2|63| 
A2|64| ## Condição para a migração
A2|65| 
A2|66| A unificação só começa depois que estiver em produção a criptografia de campos pedida pela DPO no e-mail de 03/05:
A2|67| 
A2|68| - `cpf` e `notas_clinicas` com o cast `encrypted` do Laravel;
A2|69| - coluna `cpf_hash` (HMAC-SHA256 com chave própria) para a busca por CPF;
A2|70| - dados existentes convertidos em todos os schemas.
A2|71| 
A2|72| Os casts e o `cpf_hash` já estão em produção desde 17/05 (Rafael e Juliana). Falta confirmar que o comando de conversão rodou em todos os schemas sem pendência.
A2|73| 
A2|74| ## Responsáveis e próximos passos
A2|75| 
A2|76| | Item | Responsável | Prazo |
A2|77| |------|-------------|-------|
A2|78| | Confirmar a conversão dos dados existentes (`cpf` e `notas_clinicas`) em todos os schemas | Juliana Prado | 2022-05-27 |
A2|79| | Trait `BelongsToTenant`, escopo global e middleware de identificação da clínica | Rafael Lima | 2022-06-10 |
A2|80| | Migrations com `tenant_id` nas tabelas da clínica, no schema único | Marcos Teixeira | 2022-06-10 |
A2|81| | Ajustar API `/api/v1` e jobs para carregar o tenant (token e payload) | Beatriz Nogueira | 2022-06-10 |
A2|82| | Comando único para copiar os dados de todos os schemas `clinica_<slug>` para o schema único, preenchendo `tenant_id`, com verificação de contagem por tabela | Rafael Lima | 2022-06-14 |
A2|83| | Testes de isolamento entre clínicas (criar duas clínicas e garantir que nenhuma rota, consulta ou job de uma enxergue dados da outra) | Marcos Teixeira e Beatriz Nogueira | 2022-06-14 |
A2|84| | Ensaio da migração completa em cópia do banco de produção, com tempo medido | Thiago Fonseca | 2022-06-17 |
A2|85| | Janela de migração em produção (sábado, fora do horário comercial) e plano de volta | Thiago Fonseca e Rafael Lima | a definir após o ensaio (previsão: fim de junho) |
A2|86| | Avisar a Paula para atualizar o RIPD | Rafael Lima | após a data definida |
A2|87| 
A2|88| Próxima reunião de acompanhamento: sexta, 03/06/2022, 10h.
===== FIM A2 =====

===== INICIO E1 (contexto/emails/2022-05-03-dpo-criptografia.md) =====
E1|1| > Export de thread da caixa rafael.lima@horalis.example (conta mantida em arquivo após o desligamento), gerado em 2026-09-30 por Camila Rocha. Anexos e assinaturas automáticas removidos.
E1|2| 
E1|3| ---
E1|4| 
E1|5| **De:** Paula Mendes <paula.mendes@privacidade-consultoria.example>
E1|6| **Para:** Rafael Lima <rafael.lima@horalis.example>, Helena Duarte <helena.duarte@horalis.example>
E1|7| **Data:** 2022-05-03 (terça-feira), 17:42
E1|8| **Assunto:** Re: Consulta sobre unificação da base de dados das clínicas
E1|9| 
E1|10| Rafael e Helena, boa tarde.
E1|11| 
E1|12| Obrigada pela explicação na call de ontem e pelo resumo que vocês mandaram depois. Seguem minhas considerações por escrito, como combinamos, para ficar registrado.
E1|13| 
E1|14| Entendi que a equipe está avaliando deixar de separar cada clínica no seu próprio espaço dentro do banco e passar a guardar os dados de todas as clínicas juntos, identificando a qual clínica cada registro pertence. Do ponto de vista da LGPD, isso não é proibido, mas muda o nível de proteção que hoje vem "de graça" pela separação. Por isso, a minha orientação é a seguinte:
E1|15| 
E1|16| **1. Notas clínicas e CPF precisam de criptografia em nível de campo.**
E1|17| Se os dados forem unificados, o conteúdo das notas clínicas (dado de saúde, portanto sensível) e o CPF dos pacientes devem ser gravados já criptografados pela aplicação, campo a campo. Ou seja: quem olhar diretamente a tabela vê apenas um texto embaralhado, e só a aplicação, com a chave, consegue ler.
E1|18| 
E1|19| **2. A criptografia em repouso do banco gerenciado não basta.**
E1|20| Sei que o banco na AWS já está com criptografia de disco ativada. Isso é bom e deve continuar, mas protege contra outro tipo de risco (alguém levar o disco ou um backup). Não protege contra acesso pela aplicação nem contra consultas: qualquer pessoa ou rotina com acesso ao banco, ou uma consulta mal escrita que traga registros de outra clínica, enxerga os dados em texto claro. Com tudo numa base só, é exatamente esse cenário que precisamos reduzir.
E1|21| 
E1|22| **3. A busca por CPF precisa continuar funcionando.**
E1|23| Sei que a recepção busca paciente por CPF o tempo todo. Como o CPF criptografado não pode ser pesquisado diretamente, sugiro guardar ao lado dele uma espécie de "impressão digital" do CPF: um valor calculado a partir do número com uma chave secreta (um hash com chave), que sempre dá o mesmo resultado para o mesmo CPF mas não permite voltar ao número. A busca compara essa impressão digital. A chave desse cálculo deve ficar separada do banco, como a chave de criptografia.
E1|24| 
E1|25| **4. Unificar só depois que isso estiver pronto.**
E1|26| Minha recomendação é que a migração dos dados para a base única só aconteça depois que a criptografia dos campos estiver em produção e os dados existentes já tiverem sido convertidos. Não recomendo fazer as duas coisas ao mesmo tempo nem "criptografar depois".
E1|27| 
E1|28| Além disso, recomendo:
E1|29| 
E1|30| - registrar essa mudança no relatório de impacto (RIPD) que fizemos em 2021; posso atualizar o documento quando vocês tiverem a data;
E1|31| - manter testes automatizados que garantam que uma clínica não enxerga dados de outra, já que a separação física deixa de existir;
E1|32| - restringir quem tem acesso direto ao banco de produção e manter esse acesso registrado.
E1|33| 
E1|34| Fico à disposição para uma nova conversa se a equipe técnica tiver dúvidas sobre algum ponto.
E1|35| 
E1|36| Atenciosamente,
E1|37| 
E1|38| Paula Mendes
E1|39| Encarregada de Dados (DPO), consultoria externa
E1|40| Privacidade Consultoria
E1|41| 
E1|42| ---
E1|43| 
E1|44| **De:** Rafael Lima <rafael.lima@horalis.example>
E1|45| **Para:** Paula Mendes <paula.mendes@privacidade-consultoria.example>
E1|46| **Cc:** Helena Duarte <helena.duarte@horalis.example>
E1|47| **Data:** 2022-05-04 (quarta-feira), 09:15
E1|48| **Assunto:** Re: Consulta sobre unificação da base de dados das clínicas
E1|49| 
E1|50| Oi Paula, bom dia.
E1|51| 
E1|52| Obrigado, ficou bem claro. Vamos fazer a criptografia de CPF e notas clínicas antes de qualquer unificação, com o hash para a busca por CPF do jeito que você descreveu. A Juliana já começou a olhar a parte de código esta semana.
E1|53| 
E1|54| Te aviso quando tivermos data para atualizar o RIPD.
E1|55| 
E1|56| Abraço,
E1|57| Rafael
E1|58| 
E1|59| > ---------- Mensagem encaminhada ----------
E1|60| > **De:** Rafael Lima <rafael.lima@horalis.example>
E1|61| > **Para:** Juliana Prado <juliana.prado@horalis.example>, Marcos Teixeira <marcos.teixeira@horalis.example>, Thiago Fonseca <thiago.fonseca@horalis.example>, Beatriz Nogueira <beatriz.nogueira@horalis.example>
E1|62| > **Data:** 2022-05-04 (quarta-feira), 09:21
E1|63| > **Assunto:** Fwd: Re: Consulta sobre unificação da base de dados das clínicas
E1|64| >
E1|65| > Pessoal, segue a resposta da Paula. Resumindo: CPF e notas clínicas criptografados campo a campo + hash do CPF para busca, e só depois disso a gente mexe na estrutura do banco. Vou levar isso para a reunião do dia 20.
===== FIM E1 =====

===== INICIO S1 (contexto/slack/arquitetura.md) =====
S1|1| > Export do canal #arquitetura (Slack), gerado em 2026-09-29 por Camila Rocha. Exportação do histórico completo do canal em ordem cronológica. Anexos, reações e respostas em thread foram achatados em linhas simples. Algumas mensagens apagadas pelos autores não aparecem.
S1|2| 
S1|3| [2019-05-14 10:02] Rafael Lima: criei esse canal pra gente discutir coisa de arquitetura sem perder no meio do #geral
S1|4| [2019-05-14 10:05] Juliana Prado: :+1:
S1|5| [2019-05-14 10:07] Juliana Prado: já aproveitando: o middleware de clínica tá setando o search_path certinho, testei com dois schemas aqui
S1|6| [2019-05-14 10:09] Rafael Lima: show. o `tenants:migrate` também tá rodando, roda tudo de database/migrations/tenant em cada schema
S1|7| [2019-06-03 15:40] Juliana Prado: lembrete por e-mail pronto. comando `lembretes:enviar` no cron a cada 10 min, pega quem tem atendimento nas próximas 24h e manda
S1|8| [2019-06-03 15:42] Rafael Lima: boa. por enquanto síncrono mesmo, são 3 clínicas
S1|9| [2019-07-01 09:00] Rafael Lima: MVP no ar pras três parceiras. obrigado pessoal, foi puxado
S1|10| [2019-07-01 09:03] Juliana Prado: \o/
S1|11| 
S1|12| [2020-02-11 09:14] Marcos Teixeira: bom dia. a Clínica Movimento ligou de novo reclamando que paciente recebeu o lembrete duas vezes, às vezes três
S1|13| [2020-02-11 09:15] Marcos Teixeira: olhei o log e o `lembretes:enviar` ontem às 18h levou 14 min pra rodar
S1|14| [2020-02-11 09:16] Marcos Teixeira: como o cron chama a cada 10 min, a próxima execução começa antes da anterior acabar e as duas pegam os mesmos agendamentos
S1|15| [2020-02-11 09:21] Juliana Prado: putz. quando eu escrevi isso eram 3 clínicas e rodava em 20 segundos kkk
S1|16| [2020-02-11 09:22] Juliana Prado: o envio é síncrono, uma conexão smtp por e-mail, e o smtp da VPS fica lento de tarde
S1|17| [2020-02-11 09:30] Rafael Lima: dá pra colocar withoutOverlapping no schedule como paliativo?
S1|18| [2020-02-11 09:31] Juliana Prado: dá, mas aí a execução seguinte só pula e os lembretes atrasam. resolve a duplicação, não o tempo
S1|19| [2020-02-11 09:33] Rafael Lima: então vamos tirar o envio de dentro do comando, e o withoutOverlapping entra junto
S1|20| [2020-02-11 09:35] Marcos Teixeira: fila? o laravel já tem tudo pronto pra isso
S1|21| [2020-02-11 09:36] Rafael Lima: provavelmente. amanhã a gente fecha
S1|22| [2020-02-11 11:02] Juliana Prado: por enquanto avisei a Clínica Movimento que a gente tá resolvendo
S1|23| [2020-02-12 10:10] Marcos Teixeira: pensando na fila. opções que eu vi: driver database, redis, sqs
S1|24| [2020-02-12 10:12] Marcos Teixeira: database é o mais fácil, não precisa subir nada novo, só a tabela jobs
S1|25| [2020-02-12 10:15] Rafael Lima: database eu não queria. o worker fica fazendo polling e lock na tabela jobs o tempo todo, isso pesaria no Postgres, que já fica apertado na VPS de tarde
S1|26| [2020-02-12 10:16] Rafael Lima: e ainda tem a dúvida de em qual schema essa tabela ficaria
S1|27| [2020-02-12 10:18] Juliana Prado: sqs seria legal mas a gente nem tá na aws
S1|28| [2020-02-12 10:19] Rafael Lima: pois é. não vou abrir conta na aws só pra ter fila. se um dia a gente for pra lá a gente revê
S1|29| [2020-02-12 10:21] Marcos Teixeira: então redis. sobe um container de redis na VPS e roda o worker num container separado
S1|30| [2020-02-12 10:23] Juliana Prado: redis eu topo, é leve
S1|31| [2020-02-12 10:25] Rafael Lima: fechado: redis + worker dedicado. o comando vira `lembretes:enfileirar`, só seleciona o que tem que sair e despacha um job por lembrete
S1|32| [2020-02-12 10:26] Rafael Lima: job `EnviarLembreteAgendamento`, na fila `notificacoes`. separa da default pq vai ter outras coisas lá
S1|33| [2020-02-12 10:27] Marcos Teixeira: fechou, eu pego
S1|34| [2020-02-12 10:28] Juliana Prado: e precisa de uma trava pra não despachar o mesmo lembrete duas vezes se o worker atrasar
S1|35| [2020-02-12 10:29] Marcos Teixeira: boa, dá pra fazer com um lock no cache por agendamento
S1|36| [2020-02-13 16:40] Marcos Teixeira: PR da fila aberto, quem puder revisar
S1|37| [2020-02-13 17:05] Juliana Prado: revisando
S1|38| [2020-02-13 17:48] Juliana Prado: aprovei com dois comentários bobos
S1|39| [2020-02-14 15:30] Marcos Teixeira: posso fazer deploy da fila hoje?
S1|40| [2020-02-14 15:31] Rafael Lima: sexta 15h30? nem pensar kkk segunda de manhã
S1|41| [2020-02-14 15:31] Marcos Teixeira: justo
S1|42| [2020-02-17 09:40] Marcos Teixeira: fila no ar. worker rodando no container `worker`, com supervisor reiniciando se cair
S1|43| [2020-02-17 11:20] Juliana Prado: o enfileirar tá rodando em 3 segundos agora
S1|44| [2020-02-18 09:05] Marcos Teixeira: nenhuma reclamação de duplicado desde ontem
S1|45| 
S1|46| [2020-03-10 10:02] Helena Duarte: gente, conversei com 6 clínicas essa semana e todas falam a mesma coisa: paciente não lê e-mail
S1|47| [2020-03-10 10:03] Helena Duarte: a Odonto Vila Mariana mediu, faltas subiram pra 22% em fevereiro
S1|48| [2020-03-10 10:05] Rafael Lima: o que elas pedem?
S1|49| [2020-03-10 10:06] Helena Duarte: SMS. e muitas pedem WhatsApp, mas sei que isso é mais complicado
S1|50| [2020-03-10 10:10] Juliana Prado: whatsapp oficial hoje é bem burocrático. sms dá pra fazer rápido
S1|51| [2020-03-10 10:12] Marcos Teixeira: não dá pra continuar só no e-mail e melhorar o texto/horário? tipo mandar 24h antes e de novo 2h antes
S1|52| [2020-03-10 10:14] Helena Duarte: acho que não resolve. o paciente não abre o e-mail, não é questão de horário
S1|53| [2020-03-10 10:15] Rafael Lima: concordo com a Helena. ficar só no e-mail não resolve as faltas. vamos de SMS
S1|54| [2020-03-10 10:18] Rafael Lima: provedor externo, não vou inventar nada. olhei o Twilio, API simples e tem número brasileiro
S1|55| [2020-03-10 10:22] Helena Duarte: ótimo. e um dia vai ter WhatsApp, deixa preparado
S1|56| [2020-03-10 10:24] Rafael Lima: ok. então o job não chama o Twilio direto. cria uma interface `CanalLembrete` com `enviar($paciente, $mensagem)`, e o e-mail vira só uma implementação dela
S1|57| [2020-03-10 10:24] Rafael Lima: o SMS é outra implementação. quando vier whatsapp é só mais uma
S1|58| [2020-03-10 10:25] Juliana Prado: e quem escolhe o canal? a clínica nas configurações?
S1|59| [2020-03-10 10:27] Rafael Lima: por enquanto simples: um canal pra todo mundo, configurado no .env
S1|60| [2020-03-10 10:30] Rafael Lima: eu faço a interface hoje. Marcos, você pluga o Twilio em cima?
S1|61| [2020-03-10 10:31] Marcos Teixeira: fechado
S1|62| [2020-03-11 14:10] Marcos Teixeira: conta do Twilio criada. credenciais no .env de produção, passei pro Rafael pelo cofre de senhas
S1|63| [2020-03-11 14:12] Helena Duarte: quanto custa cada sms mesmo?
S1|64| [2020-03-11 14:15] Marcos Teixeira: uns centavos, te mando a planilha
S1|65| [2020-03-16 11:45] Marcos Teixeira: SMS em produção nas 3 parceiras primeiro. o resto na semana que vem se não aparecer problema
S1|66| [2020-03-16 11:47] Helena Duarte: maravilha!!
S1|67| 
S1|68| [2020-05-06 14:20] Marcos Teixeira: o disco da VPS tá em 85%, quem cuida dos backups?
S1|69| [2020-05-06 14:24] Rafael Lima: eu. tem dump velho lá, limpo hoje
S1|70| [2020-05-06 14:25] Marcos Teixeira: valeu
S1|71| [2020-05-11 09:10] Rafael Lima: limpei, 52% agora
S1|72| [2020-10-05 16:00] Juliana Prado: alguém revisa meu PR dos status faltou e realizado? é pequeno
S1|73| [2020-10-05 16:30] Marcos Teixeira: vou olhar
S1|74| [2020-10-05 16:58] Marcos Teixeira: aprovado
S1|75| [2020-11-27 16:50] Marcos Teixeira: black friday e eu aqui querendo fazer deploy na sexta
S1|76| [2020-11-27 16:51] Juliana Prado: não
S1|77| [2020-11-27 16:51] Rafael Lima: não
S1|78| [2020-11-27 16:52] Marcos Teixeira: ok ok
S1|79| 
S1|80| [2021-02-17 10:00] Rafael Lima: Beatriz e eu fechamos o escopo do app do paciente. primeira versão: ver horários livres, marcar, ver os agendamentos e cancelar
S1|81| [2021-02-17 10:02] Beatriz Nogueira: vou precisar de uma API. hoje tudo é Blade, né?
S1|82| [2021-02-17 10:03] Rafael Lima: tudo blade. a api mora no mesmo monolito, em routes/api.php
S1|83| [2021-02-17 10:10] Beatriz Nogueira: proposta: REST com a versão na URL, `/api/v1/...`. app de loja não dá pra forçar atualização, tem paciente que vai ficar meses com a versão velha instalada
S1|84| [2021-02-17 10:11] Beatriz Nogueira: então a gente não pode quebrar contrato. se mudar muito, vira /api/v2 e a v1 continua viva até o pessoal atualizar
S1|85| [2021-02-17 10:13] Marcos Teixeira: versão no header não seria mais "correto"?
S1|86| [2021-02-17 10:15] Beatriz Nogueira: até seria, mas na URL é mais fácil de enxergar no log e de rotear. e no app é só a base url
S1|87| [2021-02-17 10:16] Rafael Lima: vai de URL. simples
S1|88| [2021-02-17 10:20] Beatriz Nogueira: autenticação: pensei em JWT com tymon/jwt-auth, que eu usava no meu emprego anterior
S1|89| [2021-02-17 10:24] Juliana Prado: jwt stateless é chato de revogar. paciente perde o celular, clínica bloqueia o paciente, como derruba o token?
S1|90| [2021-02-17 10:25] Beatriz Nogueira: blacklist no cache, ou token curto com refresh
S1|91| [2021-02-17 10:27] Rafael Lima: aí a gente reinventa sessão em cima de jwt. o Sanctum resolve: token opaco guardado no banco, revogar é apagar a linha
S1|92| [2021-02-17 10:28] Beatriz Nogueira: verdade, e é oficial do laravel, menos uma dependência de terceiro. topo Sanctum
S1|93| [2021-02-17 10:30] Rafael Lima: fechado: REST, /api/v1, Sanctum com um token por dispositivo
S1|94| [2021-02-18 15:12] Beatriz Nogueira: a tabela personal_access_tokens fica em qual schema? o paciente loga antes de a gente saber a clínica
S1|95| [2021-02-18 15:20] Rafael Lima: no schema da clínica. o app manda o slug da clínica no login e no header X-Clinica, e o middleware ajusta o search_path antes do sanctum
S1|96| [2021-02-22 11:00] Beatriz Nogueira: rascunho do contrato da v1 tá no Postman, compartilhei o workspace com vocês
S1|97| [2021-02-22 11:30] Marcos Teixeira: não apareceu nada pra mim
S1|98| [2021-02-22 11:32] Beatriz Nogueira: ops, tava no workspace privado. tenta agora
S1|99| [2021-02-22 11:33] Marcos Teixeira: foi
S1|100| [2021-03-24 10:05] Beatriz Nogueira: /api/v1 em produção. app enviado pras lojas, esperando revisão da apple
S1|101| [2021-03-24 10:06] Rafael Lima: :tada:
S1|102| 
S1|103| [2021-06-07 09:30] Rafael Lima: pessoal, o Thiago começou hoje e vai cuidar de infra. Thiago, esse é o canal onde a gente briga sobre arquitetura kkk
S1|104| [2021-06-07 09:32] Thiago Fonseca: opa, bom dia! prazer
S1|105| [2021-06-07 09:35] Rafael Lima: e pra registrar aqui: a migração da VPS pra AWS terminou na sexta. RDS, ElastiCache, aplicação e worker rodando lá. a VPS desliga dia 30
S1|106| [2021-06-07 09:36] Juliana Prado: finalmente
S1|107| [2021-06-07 09:40] Thiago Fonseca: vou passar a semana lendo o que tem de infra, depois venho com um monte de pergunta
S1|108| [2021-07-14 14:02] Thiago Fonseca: dúvida boba: nome de branch é feature/ ou feat/?
S1|109| [2021-07-14 14:05] Marcos Teixeira: feat/ e fix/. mas ninguém segue muito kkk
S1|110| [2021-07-14 14:06] Juliana Prado: eu sigo!
S1|111| [2021-07-14 14:06] Marcos Teixeira: a Juliana segue
S1|112| 
S1|113| [2021-08-10 09:12] Thiago Fonseca: subi ontem no fim do dia a segunda instância da aplicação atrás do balanceador
S1|114| [2021-08-10 10:40] Marcos Teixeira: a Helena repassou que a Clínica Movimento diz que "o anexo sumiu". o exame que a recepção subiu de manhã dá 404 quando abre
S1|115| [2021-08-10 10:42] Marcos Teixeira: e eu consegui reproduzir uma vez sim uma vez não
S1|116| [2021-08-10 10:45] Juliana Prado: anexo vai pra storage/app/anexos, disco local do servidor. upload caiu numa instância e o download na outra
S1|117| [2021-08-10 10:46] Thiago Fonseca: faz sentido. e acho que explica outra reclamação de hoje: gente sendo deslogada do nada
S1|118| [2021-08-10 10:47] Juliana Prado: sessão também tá em arquivo, storage/framework/sessions. trocou de instância, perdeu a sessão
S1|119| [2021-08-10 10:50] Rafael Lima: tira a segunda instância por enquanto
S1|120| [2021-08-10 10:51] Thiago Fonseca: tirei, voltamos pra uma até resolver
S1|121| [2021-08-10 11:05] Rafael Lima: anexos vão pro S3. download por URL pré-assinada (`temporaryUrl`), expirando em poucos minutos. o arquivo nunca fica público
S1|122| [2021-08-10 11:06] Rafael Lima: e no mesmo movimento a sessão vai pro Redis, que a gente já tem no ElastiCache
S1|123| [2021-08-10 11:08] Thiago Fonseca: eu crio o bucket com bloqueio de acesso público e criptografia, e uma role pra aplicação só com put/get nele
S1|124| [2021-08-10 11:10] Juliana Prado: eu faço o código do upload e do download
S1|125| [2021-08-10 11:12] Thiago Fonseca: e eu o disco s3 (minio no compose de dev) e um comando pra copiar o que já tá em storage/app/anexos
S1|126| [2021-08-10 11:13] Rafael Lima: sessão é só SESSION_DRIVER=redis, usa a conexão que já existe
S1|127| [2021-08-12 10:15] Thiago Fonseca: bucket e role prontos em produção
S1|128| [2021-08-12 11:40] Thiago Fonseca: comando `anexos:migrar-para-s3` no PR, ele copia arquivo por arquivo e atualiza o caminho no banco
S1|129| [2021-08-13 15:20] Thiago Fonseca: deploy disso segunda cedo, né? já aprendi a regra da sexta
S1|130| [2021-08-13 15:21] Marcos Teixeira: aprendeu rápido
S1|131| [2021-08-18 08:50] Thiago Fonseca: anexos copiados (uns 41 mil arquivos), sessão no redis, duas instâncias de volta no balanceador
S1|132| [2021-08-18 10:02] Marcos Teixeira: testei upload e download alternando instância, tudo ok
S1|133| [2021-08-18 10:05] Juliana Prado: amanhã apago os arquivos do disco local depois de conferir as contagens
S1|134| [2021-08-19 11:40] Juliana Prado: conferido e apagado
S1|135| 
S1|136| [2021-11-03 15:30] Beatriz Nogueira: alguém revisa o PR de push notification do app? toca só na api
S1|137| [2021-11-03 15:55] Rafael Lima: olho amanhã cedo
S1|138| [2022-01-19 14:00] Beatriz Nogueira: o link pra doc da api no README tá quebrado, aponta pro workspace antigo do postman
S1|139| [2022-01-19 14:08] Marcos Teixeira: arrumei, valeu
S1|140| [2022-04-12 10:18] Thiago Fonseca: Sentry cheio de "column convenio does not exist". o tenants:migrate tá rodando, uns 50s por schema
S1|141| [2022-04-12 10:19] Juliana Prado: são 380 schemas... 380 x 50s dá mais de 5 horas
S1|142| [2022-04-12 10:20] Rafael Lima: vamos pro call, link no #geral
S1|143| [2022-04-14 17:02] Thiago Fonseca: postmortem de terça no drive, quem puder lê e comenta até amanhã
S1|144| [2022-04-14 17:30] Beatriz Nogueira: li, comentei duas coisas na parte do app
S1|145| [2022-04-20 11:30] Juliana Prado: ação do postmortem feita: o `tenants:migrate` agora registra no log quanto cada schema levou
S1|146| [2022-05-20 12:30] Rafael Lima: ata da reunião de hoje tá no Notion, com os responsáveis. qualquer dúvida comenta lá
S1|147| [2022-06-27 09:10] Thiago Fonseca: janela de sábado concluída, contagens batendo em todas as tabelas. Sentry tranquilo até agora
S1|148| [2022-06-27 09:12] Rafael Lima: obrigado Thiago e todo mundo que ficou no sábado
S1|149| [2022-09-14 11:20] Marcos Teixeira: alguém sabe se o staging tá de pé? tá dando 502
S1|150| [2022-09-14 11:26] Thiago Fonseca: tava reiniciando, já voltou
S1|151| [2022-12-15 16:45] Juliana Prado: sexta é o último deploy do ano, depois só hotfix até 9/1
S1|152| [2022-12-15 16:46] Thiago Fonseca: anotado
S1|153| 
S1|154| [2023-07-05 10:00] Rafael Lima: laravel 10 + php 8.2 rodando em staging. testes passando, vou deixar uns dias antes de ir pra produção
S1|155| [2023-07-05 10:04] Beatriz Nogueira: a api não mudou nada pra fora, né?
S1|156| [2023-07-05 10:05] Rafael Lima: nada, só dependência. e o composer.lock vai passar a ser versionado
S1|157| [2023-08-01 14:30] Beatriz Nogueira: só pra registrar: o app 3.0 continua usando /api/v1, não precisou de v2
S1|158| [2023-08-01 14:31] Rafael Lima: ótimo
S1|159| [2024-02-07 09:40] Thiago Fonseca: atualização do RDS agendada pra quinta 22h, uns 10 min de indisponibilidade
S1|160| [2024-02-07 09:42] Marcos Teixeira: :+1:
S1|161| 
S1|162| [2024-03-12 09:50] Thiago Fonseca: ontem à tarde o provedor de SMS ficou instável (Twilio estourando timeout direto) e vi job de lembrete preso e alguns repetidos
S1|163| [2024-03-12 09:52] Thiago Fonseca: o job tava com timeout de 120s e 5 tentativas, e o worker com o timeout default de 60s. o worker matava o job antes, ele voltava pra fila, e às vezes o SMS já tinha saído
S1|164| [2024-03-12 09:55] Thiago Fonseca: vou ajustar no `EnviarLembreteAgendamento`: `$timeout = 30`, `$tries = 3` e `$backoff` de 30, 120 e 300 segundos
S1|165| [2024-03-12 09:56] Thiago Fonseca: e no worker `--tries=3 --timeout=60`, um pouco acima do job
S1|166| [2024-03-12 09:57] Marcos Teixeira: faz sentido. o retry_after da conexão redis tem que ser maior que o timeout do worker tbm
S1|167| [2024-03-12 09:58] Thiago Fonseca: sim, já tá em 90
S1|168| [2024-03-12 10:01] Rafael Lima: :+1: manda
S1|169| [2024-03-13 11:20] Thiago Fonseca: no ar. nenhum job preso desde ontem
S1|170| 
S1|171| [2024-06-28 17:00] Rafael Lima: último dia por aqui. foi um prazer construir isso com vocês. o canal é de vocês agora
S1|172| [2024-06-28 17:03] Beatriz Nogueira: vai fazer falta!
S1|173| [2024-06-28 17:04] Thiago Fonseca: valeu por tudo, Rafael
S1|174| [2024-08-05 10:15] Camila Rocha: oi pessoal! sou a Camila, comecei hoje como tech lead. vou ler o histórico daqui com calma
S1|175| [2024-08-05 10:17] Marcos Teixeira: bem-vinda! boa sorte com o histórico kkk
S1|176| [2024-08-05 10:18] Beatriz Nogueira: bem-vinda Camila!
S1|177| [2025-03-11 15:00] Thiago Fonseca: compose de dev agora espera o postgres e roda migrate e seed sozinho na primeira subida
S1|178| [2025-03-11 15:12] Camila Rocha: testei do zero aqui, subiu sem erro
===== FIM S1 =====

===== INICIO S2 (contexto/slack/geral.md) =====
S2|1| > Export do canal #geral (Slack), gerado em 2026-09-29 por Camila Rocha. Recorte de 2022 em diante; o histórico anterior é quase todo de avisos de reunião, aniversários e links de documentos que não existem mais. Anexos, reações e respostas em thread foram achatados em linhas simples.
S2|2| 
S2|3| [2022-01-10 09:02] Helena Duarte: bom dia, pessoal! feliz 2022. reunião geral na quinta às 10h, link no convite
S2|4| [2022-01-10 09:10] Marcos Teixeira: bom dia!
S2|5| [2022-02-04 16:20] Helena Duarte: fechamos contrato com a Rede Fisio Mais, 9 unidades. entram em março
S2|6| [2022-02-04 16:22] Beatriz Nogueira: uhuuul
S2|7| [2022-02-04 16:23] Rafael Lima: boa Helena!
S2|8| [2022-03-18 11:00] Thiago Fonseca: aviso: o coworking vai ter dedetização sexta que vem, todo mundo em home office no dia 25
S2|9| [2022-03-18 11:02] Juliana Prado: amo dedetização
S2|10| [2022-04-12 10:31] Helena Duarte: gente, várias clínicas ligando com erro no sistema. o time técnico já tá sabendo?
S2|11| [2022-04-12 10:33] Rafael Lima: sim, é o deploy de hoje. migration ainda rodando. call aberta pra quem tá envolvido, link da call no convite
S2|12| [2022-04-12 10:35] Helena Duarte: ok. o que eu falo pros clientes?
S2|13| [2022-04-12 10:38] Rafael Lima: que é uma atualização em andamento e que vai voltando clínica por clínica ao longo do dia. te passo previsão às 12h
S2|14| [2022-04-12 15:50] Rafael Lima: tudo normalizado. obrigado pela paciência, postmortem sai essa semana
S2|15| [2022-04-12 15:52] Helena Duarte: ufa. obrigada
S2|16| [2022-06-14 17:30] Helena Duarte: lembrando: quinta é Corpus Christi, sexta é ponte. bom descanso
S2|17| [2022-06-14 17:31] Thiago Fonseca: :palm_tree:
S2|18| [2022-07-20 09:15] Beatriz Nogueira: hoje é aniversário do Marcos! tem bolo na copa às 16h
S2|19| [2022-07-20 09:16] Marcos Teixeira: não precisava kkk
S2|20| [2022-07-20 16:40] Juliana Prado: o bolo acabou em 7 minutos, recorde
S2|21| [2022-10-03 10:00] Helena Duarte: cliente novo: Instituto Ortopédico Serra Azul, 4 unidades e 38 profissionais. maior conta até agora
S2|22| [2022-10-03 10:02] Rafael Lima: :rocket:
S2|23| [2022-10-03 10:03] Thiago Fonseca: boa!
S2|24| 
S2|25| [2022-11-08 21:12] Helena Duarte: gente, desculpa o horário. a recepção da Clínica Movimento me ligou: os lembretes estão saindo 3 horas adiantados
S2|26| [2022-11-08 21:13] Helena Duarte: paciente com consulta amanhã às 9h recebeu o lembrete hoje às 6h da manhã. ela disse que o lembrete costuma chegar no fim da manhã do dia anterior
S2|27| [2022-11-08 21:15] Helena Duarte: e outras duas clínicas mandaram msg parecida à tarde, achei que era coincidência
S2|28| [2022-11-08 21:28] Juliana Prado: vi agora, vou olhar
S2|29| [2022-11-08 21:30] Marcos Teixeira: tô online tbm se precisar
S2|30| [2022-11-08 21:52] Juliana Prado: achei. no `lembretes:enfileirar` a comparação de horário tá sendo feita em UTC
S2|31| [2022-11-08 21:53] Juliana Prado: a consulta usa o `now()` do Postgres, que roda em UTC, e o horário do agendamento tá gravado no horário de Brasília. aí ele acha que já é 3h mais tarde e enfileira adiantado
S2|32| [2022-11-08 21:55] Marcos Teixeira: isso veio na reescrita do comando na unificação, em junho? como ninguém reclamou antes?
S2|33| [2022-11-08 21:56] Juliana Prado: veio. lembrete de 24h chegando 27h antes ninguém percebe. quem reclamou foi quem recebeu de madrugada
S2|34| [2022-11-08 22:05] Rafael Lima: tô aqui. precisa de ajuda?
S2|35| [2022-11-08 22:06] Juliana Prado: não, já tô com a correção, só escrevendo o teste com o fuso de São Paulo
S2|36| [2022-11-08 22:30] Juliana Prado: mais uns minutos, quero rodar a suíte inteira
S2|37| [2022-11-08 23:41] Juliana Prado: hotfix no ar. o "agora" é calculado em PHP no fuso de cada clínica antes de comparar, e o teste roda com relógio fixo
S2|38| [2022-11-08 23:42] Juliana Prado: lembretes que já estavam na fila pra amanhã eu reenfileirei com o horário certo
S2|39| [2022-11-08 23:43] Rafael Lima: valeu Ju, vai dormir
S2|40| [2022-11-08 23:45] Helena Duarte: obrigada!!! amanhã cedo eu aviso as clínicas
S2|41| [2022-11-09 09:10] Helena Duarte: avisei as três clínicas, todas tranquilas
S2|42| [2022-11-09 09:25] Juliana Prado: conferi o log da noite, nenhum lembrete adiantado depois do hotfix
S2|43| [2022-12-12 14:00] Helena Duarte: confraternização dia 16, sexta, no bar de sempre. confirmem até quarta
S2|44| [2022-12-12 14:05] Beatriz Nogueira: confirmada
S2|45| [2022-12-12 14:06] Thiago Fonseca: confirmado
S2|46| [2022-12-12 14:20] Marcos Teixeira: vou
S2|47| [2022-12-12 14:31] Juliana Prado: eu também
S2|48| 
S2|49| [2023-01-10 10:00] Marcos Teixeira: pessoal, troquei o php-cs-fixer pelo Pint (o formatador oficial do laravel). config fica no pint.json na raiz
S2|50| [2023-01-10 10:01] Marcos Teixeira: vai ter um commit grande só de formatação, uns 120 arquivos. subo umas 11h
S2|51| [2023-01-10 10:02] Marcos Teixeira: depois disso todo mundo dá rebase na main antes de continuar o que está fazendo, senão o conflito vai ser feio
S2|52| [2023-01-10 10:05] Beatriz Nogueira: dá pra ignorar esse commit no blame?
S2|53| [2023-01-10 10:07] Marcos Teixeira: dá com --ignore-rev no blame. mando o hash aqui depois
S2|54| [2023-01-10 10:10] Juliana Prado: tenho um PR aberto, mergeio antes?
S2|55| [2023-01-10 10:12] Marcos Teixeira: mergeia até 10h50 que eu espero
S2|56| [2023-01-10 11:20] Marcos Teixeira: commit de formatação na main. rebase, pessoal
S2|57| [2023-01-11 09:30] Thiago Fonseca: rebase feito, sem dor
S2|58| [2023-01-11 09:41] Beatriz Nogueira: o meu deu conflito em 3 arquivos mas foi tranquilo
S2|59| [2023-02-16 17:00] Helena Duarte: segunda e terça de carnaval não tem expediente. quarta volta ao meio-dia
S2|60| [2023-02-16 17:02] Marcos Teixeira: :confetti_ball:
S2|61| [2023-04-19 09:20] Beatriz Nogueira: a máquina de café do coworking quebrou de novo
S2|62| [2023-04-19 09:21] Thiago Fonseca: dia triste
S2|63| [2023-04-19 11:45] Beatriz Nogueira: voltou!
S2|64| 
S2|65| [2023-05-09 11:00] Marcos Teixeira: as clínicas grandes reclamam da busca de pacientes: se a recepção digita o nome com erro ou sem acento não acha
S2|66| [2023-05-09 11:01] Marcos Teixeira: o Thiago e eu queremos testar a busca com Laravel Scout + Meilisearch
S2|67| [2023-05-09 11:02] Thiago Fonseca: eu subo o meilisearch num container do lado do worker, é leve
S2|68| [2023-05-09 11:05] Helena Duarte: o que é isso em português? kkk
S2|69| [2023-05-09 11:07] Marcos Teixeira: um buscador que entende quando a pessoa digita "Joao Sauza" querendo dizer "João Souza"
S2|70| [2023-05-09 11:08] Helena Duarte: ah, isso eu quero
S2|71| [2023-05-09 11:10] Rafael Lima: ok, mas é teste. duas semanas e a gente decide
S2|72| [2023-05-09 11:12] Marcos Teixeira: fechado. vamos testar duas semanas e trazemos os números
S2|73| [2023-05-18 16:00] Marcos Teixeira: indexação inicial feita, a busca por nome do painel tá usando o Scout
S2|74| [2023-05-24 10:00] Juliana Prado: alguém viu que o índice da Serra Azul ficou desatualizado ontem? paciente novo não aparecia na busca
S2|75| [2023-05-24 10:05] Thiago Fonseca: o meilisearch reiniciou de madrugada e as atualizações daquela hora se perderam. reindexei e vou colocar alerta
S2|76| [2023-06-06 10:30] Marcos Teixeira: resultado do teste da busca: não compensou
S2|77| [2023-06-06 10:31] Marcos Teixeira: é mais um serviço pra manter (índice, reindexação quando falha, backup, alerta), e pro volume atual a diferença foi pequena
S2|78| [2023-06-06 10:32] Thiago Fonseca: a maior clínica tem uns 30 mil pacientes. a busca de hoje no banco dá conta, e se precisar dá pra melhorar o filtro por nome
S2|79| [2023-06-06 10:33] Rafael Lima: tranquilo, era pra isso que servia o teste. pode reverter
S2|80| [2023-06-06 10:35] Marcos Teixeira: revertido: três reverts na main, sai o Scout, o meilisearch do compose e a busca nova
S2|81| [2023-06-07 14:10] Thiago Fonseca: container do meilisearch desligado
S2|82| [2023-07-25 16:00] Helena Duarte: reunião geral sexta 10h, vou mostrar os números do semestre
S2|83| [2023-07-25 16:03] Beatriz Nogueira: :+1:
S2|84| 
S2|85| [2023-09-12 10:00] Rafael Lima: anúncio: a partir de hoje o WhatsApp é o canal principal dos lembretes em todas as clínicas. SMS fica de fallback
S2|86| [2023-09-12 10:01] Rafael Lima: o whatsapp só vai pra paciente com `aceita_whatsapp` marcado. sem aceite, ou se a mensagem falhar, sai SMS como antes
S2|87| [2023-09-12 10:02] Rafael Lima: números do piloto (40 clínicas, julho e agosto): faltas caíram de 18% pra 11%
S2|88| [2023-09-12 10:03] Helena Duarte: GENTE!!! 18 pra 11!!!
S2|89| [2023-09-12 10:03] Helena Duarte: eu peço isso desde 2020 kkkkk obrigada time, de verdade
S2|90| [2023-09-12 10:05] Marcos Teixeira: entrou como mais uma implementação do `CanalLembrete`, com uma cadeia que tenta o whatsapp e cai pro sms. quase não mexemos no job
S2|91| [2023-09-12 10:06] Juliana Prado: a interface de 2020 se pagou
S2|92| [2023-09-12 10:09] Beatriz Nogueira: o aceite fica no cadastro do paciente no painel. no app entra na próxima versão
S2|93| [2023-09-12 10:15] Thiago Fonseca: pergunta de quem chegou depois: por que não ficamos só no SMS, já que funcionava?
S2|94| [2023-09-12 10:18] Rafael Lima: o SMS é o 18% do piloto. é caro por mensagem e paciente lê muito menos que whatsapp
S2|95| [2023-09-12 10:20] Thiago Fonseca: e por que direto na Cloud API da Meta e não num BSP? achei que era o caminho mais comum
S2|96| [2023-09-12 10:24] Juliana Prado: olhamos dois BSPs. cobram por mensagem em cima do que a meta já cobra, e seria mais um intermediário guardando dado de paciente
S2|97| [2023-09-12 10:25] Rafael Lima: e a Cloud API direta ficou simples: template aprovado no gerenciador da Meta e uma chamada HTTP por lembrete
S2|98| [2023-09-12 10:27] Thiago Fonseca: entendi, faz sentido
S2|99| [2023-09-12 10:30] Helena Duarte: posso divulgar os números pros clientes?
S2|100| [2023-09-12 10:32] Rafael Lima: pode, só fala "nas clínicas do piloto"
S2|101| [2023-09-13 09:40] Helena Duarte: post no linkedin no ar, já teve 3 clínicas pedindo demo
S2|102| [2023-09-13 09:42] Beatriz Nogueira: :fire:
S2|103| [2023-10-17 15:00] Helena Duarte: montando a apresentação pro conselho. o custo de infra caiu bem desde o ano passado, né? a unificação do banco foi pra economizar no RDS
S2|104| [2023-10-17 15:04] Thiago Fonseca: sim, a conta caiu bastante depois disso
S2|105| [2023-10-17 15:05] Helena Duarte: perfeito, vou colocar no slide
S2|106| [2023-11-14 09:00] Thiago Fonseca: hoje é aniversário da Beatriz! parabéns!
S2|107| [2023-11-14 09:02] Helena Duarte: parabéns Bia!!
S2|108| [2023-11-14 09:05] Beatriz Nogueira: obrigadaaa
S2|109| [2023-12-19 17:30] Juliana Prado: pessoal, hoje é meu último dia. foram quase cinco anos, desde a primeira linha de código. obrigada por tudo
S2|110| [2023-12-19 17:32] Helena Duarte: Ju, o Horalis não existiria sem você. sucesso!
S2|111| [2023-12-19 17:33] Rafael Lima: obrigado por tudo, Juliana
S2|112| [2023-12-19 17:35] Marcos Teixeira: vai fazer muita falta
S2|113| [2023-12-19 17:36] Beatriz Nogueira: :heart:
S2|114| 
S2|115| [2024-01-08 09:05] Helena Duarte: bom dia e feliz 2024! reunião geral quinta às 10h
S2|116| [2024-04-02 11:00] Helena Duarte: cliente novo: Clínica Bem Viver, 6 unidades em Campinas
S2|117| [2024-04-02 11:03] Thiago Fonseca: boa!
S2|118| [2024-06-28 16:50] Helena Duarte: hoje é o último dia do Rafael. foram cinco anos construindo isso juntos. obrigada, sócio
S2|119| [2024-06-28 16:55] Rafael Lima: obrigado vocês. tô a um zap de distância
S2|120| [2024-08-05 09:30] Helena Duarte: bem-vinda, Camila Rocha, nossa nova tech lead!
S2|121| [2024-08-05 09:32] Camila Rocha: obrigada! ansiosa pra conhecer todo mundo
S2|122| [2024-08-05 09:33] Marcos Teixeira: bem-vinda!
S2|123| [2024-11-20 10:00] Helena Duarte: lembrando que hoje é feriado em SP, quem estiver trabalhando de outro estado fica à vontade
S2|124| [2024-12-13 15:00] Camila Rocha: congelamento de deploy de 20/12 a 6/1, só hotfix
S2|125| [2025-02-03 10:00] Helena Duarte: chegamos a 900 clínicas ativas. obrigada time!
S2|126| [2025-02-03 10:02] Camila Rocha: :tada:
S2|127| [2025-07-22 09:15] Beatriz Nogueira: café da manhã de boas-vindas pros estagiários sexta, na copa
===== FIM S2 =====

===== INICIO D1 (docs/ARQUITETURA.md) =====
D1|1| # Arquitetura do Horalis
D1|2| 
D1|3| Última atualização: julho de 2019 (Rafael)
D1|4| 
D1|5| Este documento descreve como o Horalis está organizado. A ideia é que qualquer pessoa nova no time consiga entender o sistema lendo só isto antes de abrir o código.
D1|6| 
D1|7| ## Visão geral
D1|8| 
D1|9| O Horalis é uma aplicação web para clínicas pequenas e médias marcarem consultas. A recepção e os profissionais usam o painel pelo navegador. Os pacientes não acessam o sistema: só recebem os lembretes por e-mail.
D1|10| 
D1|11| É um monólito Laravel (5.8) com as telas renderizadas no servidor em Blade. Não existe front-end separado nem build de JavaScript: cada tela é uma view Blade e o visual vem de um CSS simples em `public/css/painel.css`.
D1|12| 
D1|13| ```
D1|14| navegador --> nginx --> PHP-FPM (Laravel) --> PostgreSQL
D1|15|                               |
D1|16|                               +--> disco local (storage/app/anexos)
D1|17| 
D1|18| cron --> php artisan schedule:run --> lembretes:enviar --> SMTP
D1|19| ```
D1|20| 
D1|21| ## Banco de dados e clínicas
D1|22| 
D1|23| O banco é PostgreSQL. Cada clínica tem o seu próprio schema dentro do mesmo banco:
D1|24| 
D1|25| - o schema `public` guarda só o que é comum a todas: a tabela `tenants` (as clínicas, com o nome do schema de cada uma) e a `users` (login da equipe);
D1|26| - cada clínica tem um schema `clinica_<slug>` com as tabelas do dia a dia: profissionais, serviços, disponibilidades, bloqueios, pacientes, agendamentos e anexos.
D1|27| 
D1|28| O isolamento por schema existe por causa da LGPD. Os dados de saúde de uma clínica nunca ficam na mesma tabela que os de outra, então um filtro esquecido numa consulta não tem como mostrar o paciente de outra clínica. Essa foi a orientação do advogado da empresa.
D1|29| 
D1|30| Na prática:
D1|31| 
D1|32| - o middleware `DefinirSchemaTenant` pega a clínica do usuário logado e troca o `search_path` da conexão para `clinica_<slug>, public`;
D1|33| - as migrations das tabelas da clínica ficam em `database/migrations/tenant` e rodam em todos os schemas com `php artisan tenants:migrate`;
D1|34| - as migrations do `public` continuam em `database/migrations` e rodam com o `php artisan migrate` de sempre;
D1|35| - clínica nova: `php artisan tenants:criar "Nome da Clínica" admin@clinica.example` cria o registro, o schema e o usuário admin.
D1|36| 
D1|37| Toda migration nova de tabela da clínica vai para `database/migrations/tenant`. Se for para a pasta normal, a tabela é criada só no `public` e a tela quebra.
D1|38| 
D1|39| ## Agenda
D1|40| 
D1|41| - `disponibilidades`: faixas de horário de cada profissional por dia da semana;
D1|42| - `bloqueios`: dias em que o profissional, ou a clínica inteira, não atende;
D1|43| - `agendamentos`: paciente, profissional, serviço, início, fim e status (agendado, confirmado ou cancelado).
D1|44| 
D1|45| O fim do agendamento é calculado pela duração do serviço. Não deixamos dois agendamentos do mesmo profissional se sobreporem.
D1|46| 
D1|47| ## Lembretes
D1|48| 
D1|49| O paciente recebe um e-mail de lembrete com até 24 horas de antecedência. Quem envia é o comando `php artisan lembretes:enviar`, agendado no `app/Console/Kernel.php` para rodar a cada 10 minutos; o cron do servidor chama o `schedule:run` a cada minuto.
D1|50| 
D1|51| O comando passa por todas as clínicas, busca os agendamentos das próximas 24 horas que ainda não tiveram lembrete, envia o e-mail na hora (de forma síncrona, pelo SMTP configurado no `.env`) e grava `lembrete_enviado_em`.
D1|52| 
D1|53| ## Anexos
D1|54| 
D1|55| Exames e documentos enviados pela recepção ficam no disco local do servidor, em `storage/app/anexos` (disco `anexos` no `config/filesystems.php`), separados por agendamento. O download passa pelo Laravel (`GET /anexos/{id}`), que confere o login antes de entregar o arquivo.
D1|56| 
D1|57| ## Autenticação
D1|58| 
D1|59| Login por e-mail e senha, só para a equipe da clínica. A sessão é a padrão do Laravel, em arquivo (`storage/framework/sessions`). Papéis: admin, recepção e profissional.
D1|60| 
D1|61| ## Infraestrutura
D1|62| 
D1|63| Produção roda numa única VPS: nginx, PHP-FPM, PostgreSQL e o cron no mesmo servidor, com backup diário do banco feito pelo provedor.
D1|64| 
D1|65| No desenvolvimento usamos o `docker-compose.yml` da raiz (app, nginx, postgres e mailhog, que mostra os e-mails em http://localhost:8025). O deploy é feito com `scripts/deploy.sh`.
D1|66| 
D1|67| ## Próximos passos
D1|68| 
D1|69| - App do paciente em React Native, consumindo uma API GraphQL.
D1|70| - Separar a agenda num microsserviço em 2020, quando o número de clínicas justificar.
===== FIM D1 =====

===== INICIO P1 (docs/postmortems/2022-04-12-deploy-travado.md) =====
P1|1| # Postmortem: deploy travado na migration de 12/04/2022
P1|2| 
P1|3| - **Autor:** Thiago Fonseca
P1|4| - **Data do documento:** 2022-04-14
P1|5| - **Data do incidente:** 2022-04-12 (terça-feira)
P1|6| - **Revisado por:** Rafael Lima, Juliana Prado
P1|7| - **Status:** ações em andamento
P1|8| 
P1|9| ## Resumo
P1|10| 
P1|11| Na terça-feira, 12/04/2022, a release 2.14 (campo de convênio no agendamento) foi publicada em horário comercial. A release exigia uma coluna nova, `convenio`, na tabela `agendamentos` de todos os schemas de clínica. O comando `php artisan tenants:migrate`, que aplica as migrations de `database/migrations/tenant` schema por schema, precisou passar por 380 schemas e levou cerca de 5h30 para terminar.
P1|12| 
P1|13| Durante esse intervalo, schemas já migrados e schemas ainda não migrados conviveram com o código novo no ar. As clínicas cujos schemas ainda não tinham a coluna receberam erro 500 no painel e no app do paciente até a migration chegar nelas.
P1|14| 
P1|15| ## Impacto
P1|16| 
P1|17| - Duração total: das 10h12 às 15h44 (aprox. 5h30).
P1|18| - Clínicas afetadas: todas as 380 ficaram com erro em algum momento, porque o código novo foi para as duas instâncias antes da migration começar. O tempo de indisponibilidade de cada clínica dependeu da posição do schema na ordem de execução (ordem alfabética do slug): as primeiras ficaram poucos minutos fora, as últimas mais de cinco horas.
P1|19| - Painel (Blade): erro 500 na agenda, na tela de novo agendamento e na ficha do paciente para clínicas não migradas.
P1|20| - App do paciente: erro 500 em `GET /api/v1/agendamentos` e no fluxo de marcação para as mesmas clínicas.
P1|21| - Lembretes: jobs da fila `notificacoes` falharam para clínicas não migradas. Parte foi reprocessada à tarde; estimamos cerca de 1.900 lembretes que saíram com atraso e cerca de 300 que não saíram (horário do atendimento já tinha passado quando reprocessamos).
P1|22| - Suporte: 112 chamados abertos no dia; a Helena fez contato direto com as 15 maiores contas.
P1|23| - Não houve perda nem vazamento de dados.
P1|24| 
P1|25| ## Contexto da infraestrutura
P1|26| 
P1|27| - Postgres gerenciado na AWS (RDS), uma instância, com um schema por clínica (`clinica_<slug>`).
P1|28| - Duas instâncias da aplicação Laravel atrás de um balanceador.
P1|29| - Um contêiner de worker para as filas.
P1|30| - Redis gerenciado (ElastiCache) para fila e sessões.
P1|31| - Sentry para erros.
P1|32| - O deploy é feito pela pipeline: atualiza o código nas duas instâncias, roda `php artisan tenants:migrate` e reinicia o worker.
P1|33| 
P1|34| ## Linha do tempo (12/04/2022, horário de Brasília)
P1|35| 
P1|36| | Horário | Evento |
P1|37| |---------|--------|
P1|38| | 10h05 | Rafael aprova o merge da release 2.14 e dispara o deploy. |
P1|39| | 10h09 | Código novo ativo nas duas instâncias. |
P1|40| | 10h12 | `tenants:migrate` começa pelo primeiro schema. |
P1|41| | 10h14 | Sentry abre alerta de `SQLSTATE[42703]: Undefined column: 7 ERROR: column "convenio" does not exist` em volume alto. |
P1|42| | 10h20 | Thiago confirma que o comando está rodando e que cada schema leva perto de 50 segundos (a migration cria a coluna e um índice em `agendamentos`, que é grande nas clínicas antigas). |
P1|43| | 10h31 | Primeiros chamados de suporte. Helena avisa no #geral. |
P1|44| | 10h40 | Discussão sobre rollback. Os schemas já migrados funcionavam com o código novo; desfazer exigiria rodar o `down` em cada schema migrado, com o mesmo problema de tempo. Decidido seguir em frente. |
P1|45| | 11h05 | Juliana tenta abrir uma segunda execução do comando para acelerar; interrompida em seguida por risco de dois processos pegarem o mesmo schema. Ficou só a execução original. |
P1|46| | 11h30 | Helena começa contato com as maiores contas e passa a informar previsão por letra do nome da clínica. |
P1|47| | 12h50 | Aprox. 140 schemas migrados. Rafael publica estimativa de término às 15h45. |
P1|48| | 13h20 | Marcos pausa o worker para parar de acumular falhas de lembretes das clínicas não migradas. |
P1|49| | 15h44 | Último schema migrado. Erros 500 cessam no Sentry. |
P1|50| | 15h50 | Worker religado; jobs falhos reenviados com `queue:retry`. |
P1|51| | 16h30 | Verificação manual por amostragem em 20 clínicas. Incidente encerrado. |
P1|52| 
P1|53| ## Causa raiz
P1|54| 
P1|55| A combinação de três fatores:
P1|56| 
P1|57| 1. **Migration por schema, em sequência.** O `tenants:migrate` percorre os schemas um a um. O tempo total é a soma do tempo de cada schema, e cresce com o número de clínicas. Com 380 clínicas e uma migration que cria índice em tabela grande, o deploy passou de 5 horas. Em 2020, com cerca de 60 clínicas, uma migration parecida levava uns 10 minutos, e ninguém percebeu a curva.
P1|58| 2. **Código novo publicado antes de todos os schemas estarem migrados.** A pipeline troca o código primeiro e migra depois. Com um schema só, isso passa despercebido em segundos; com centenas, abre uma janela longa em que parte das clínicas está num estado e parte no outro.
P1|59| 3. **Release em horário comercial.** O deploy foi disparado às 10h de uma terça, horário de pico de uso pela recepção das clínicas.
P1|60| 
P1|61| Fator contribuinte: o comando mostra só a barra de progresso, sem tempo por schema nem estimativa. Só descobrimos o tempo por schema olhando o log manualmente.
P1|62| 
P1|63| ## O que funcionou
P1|64| 
P1|65| - O Sentry detectou o problema em dois minutos e agrupou os erros por mensagem, o que deixou claro que era a coluna faltando.
P1|66| - A decisão de não fazer rollback foi correta: teria custado o mesmo tempo e deixado o sistema no mesmo estado misto.
P1|67| - A comunicação da Helena com as clínicas maiores evitou cancelamentos (nenhum registrado até a data deste documento).
P1|68| - Os jobs de lembrete ficaram no Redis e puderam ser reprocessados.
P1|69| 
P1|70| ## O que não funcionou
P1|71| 
P1|72| - Não havia como saber, antes do deploy, quanto tempo a migration levaria no conjunto de schemas.
P1|73| - A tentativa de paralelizar na mão quase causou um problema maior.
P1|74| - Não existe procedimento para pausar o worker durante deploy com migration.
P1|75| 
P1|76| ## Ações
P1|77| 
P1|78| | Ação | Responsável | Prazo |
P1|79| |------|-------------|-------|
P1|80| | Avaliar o modelo de multi-tenancy (responsável: Rafael) | Rafael Lima | 2022-05-20 |
P1|81| | Janela de deploy fora do horário comercial | Thiago Fonseca | imediato |
P1|82| | Registrar o tempo de cada schema no log do `tenants:migrate` | Juliana Prado | 2022-04-22 |
P1|83| | Pausar o worker automaticamente durante deploys com migration de tenant | Marcos Teixeira | 2022-04-29 |
P1|84| | Alerta no Sentry quando um mesmo erro passar de 500 eventos em 5 minutos | Thiago Fonseca | 2022-04-22 |
P1|85| | Modelo de comunicado para clínicas em incidentes longos | Helena Duarte | 2022-04-29 |
P1|86| 
P1|87| Enquanto a avaliação do modelo de multi-tenancy não for concluída, migrations que alteram tabelas grandes devem ser revisadas pelo Rafael antes do merge e só entram em deploys feitos depois das 20h.
===== FIM P1 =====

