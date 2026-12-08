# P001 — Resposta do passe independente do SubQ (D2)

Resposta integral do `subq::subq-savant-1.4` ao prompt em `plans/state_prompt_passe_subq.md`, em 2026-12-08 (13:28:21 a 13:34:20, 65.494 tokens, US$ 0,0221 reportados pelo launcher). Texto cru entre marcadores, sem edição.

`````
## D01 — Monólito Laravel com telas Blade, sem front-end separado

- data_do_primeiro_registro: 2019-04-01, commit 92b00f0 ("remove frontend do skeleton, vamos de blade puro")
- commits: c5c258b (2019-04-01) → 92b00f0 (2019-04-01)
- documento: A1|34-43; D1|11
- motivo: "com três meses de prazo, não há espaço para aprender stack nova nem para manter dois projetos (API + front)" (A1|39)
- alternativas: "back-end em Node com uma SPA em React" (A1|42); "porque ninguém do time tem experiência real com essa combinação e o prazo do MVP não comporta a curva de aprendizado" (A1|43)
- desfeita_ou_alterada: nao
- divergencia: nao

## D02 — Isolar cada clínica em um schema próprio no Postgres

- data_do_primeiro_registro: 2019-04-02, A1|57 (a data da reunião está em A1|5)
- commits: 3b304c1 (2019-05-06) → 7a4da6a (2019-05-08) → 797ec44 (2019-05-10) → 47031f4 (2019-05-17)
- documento: A1|55-62; D1|23-37; S1|5-6
- motivo: "pelo risco de vazamento de dados entre clínicas: basta uma consulta sem o filtro para mostrar dados de outra clínica. Com schemas separados, uma consulta esquecida não enxerga outra clínica" (A1|60)
- alternativas: "banco único com uma coluna `clinica_id` em cada tabela, filtrando por ela nas consultas" (A1|59)
- desfeita_ou_alterada: sim: A2|46-55 escolhe o schema único com `tenant_id`; commits 396964c (2022-06-07) → e75b0d0 (2022-06-08) → 08fab1a (2022-06-09) → f60eb60 (2022-06-14) → f61f605 (2022-06-21) → 827b1b7 (2022-06-28, "refactor: remove schema por clínica"); d7a7363 (2022-08-09) remove os comandos de migração já executados
- divergencia: nao

## D03 — Trocar o envio síncrono de lembretes por fila Redis com worker dedicado

- data_do_primeiro_registro: 2020-02-12, S1|31 (mensagem das 10:25) e commit e4cf1d5 no mesmo dia
- commits: e4cf1d5 (2020-02-12) → 2fb26b9 (2020-02-13) → d79772d (2020-02-17)
- documento: S1|12-44
- motivo: "database eu não queria. o worker fica fazendo polling e lock na tabela jobs o tempo todo, isso pesaria no Postgres, que já fica apertado na VPS de tarde" (S1|25)
- alternativas: "database é o mais fácil, não precisa subir nada novo, só a tabela jobs" (S1|24); "sqs seria legal mas a gente nem tá na aws" (S1|27); "não vou abrir conta na aws só pra ter fila" (S1|28)
- desfeita_ou_alterada: nao
- divergencia: nao

## D04 — Abstrair os canais de lembrete na interface `CanalLembrete`

- data_do_primeiro_registro: 2020-03-10, S1|56 e commit 850b301
- commits: 850b301 (2020-03-10) → 8aad430 (2020-03-12)
- documento: S1|46-66
- motivo: "quando vier whatsapp é só mais uma" (S1|57)
- alternativas: "não dá pra continuar só no e-mail e melhorar o texto/horário? tipo mandar 24h antes e de novo 2h antes" (S1|51); "acho que não resolve. o paciente não abre o e-mail, não é questão de horário" (S1|52)
- desfeita_ou_alterada: nao revertida; recebeu novas implementações (SMS em 8aad430, WhatsApp em 174d1ba) e o canal de e-mail foi removido em 5b4aca3 (2023-12-05)
- divergencia: nao

## D05 — Versionar a API do app na URL (`/api/v1`)

- data_do_primeiro_registro: 2021-02-17, S1|83
- commits: 4381c6b (2021-03-02) → e75f608 (2021-03-04) → c1f87bc (2021-03-09) → 5d1b376 (2021-03-11) → b267361 (2021-03-17) → 4f09b9c (2021-03-23)
- documento: S1|80-100
- motivo: "app de loja não dá pra forçar atualização, tem paciente que vai ficar meses com a versão velha instalada" (S1|83)
- alternativas: "versão no header" (S1|85); "até seria, mas na URL é mais fácil de enxergar no log e de rotear" (S1|86)
- desfeita_ou_alterada: nao; em 2023 o app 3.0 continua usando `/api/v1` (S1|157)
- divergencia: nao

## D06 — Autenticar a API com Sanctum em vez de JWT

- data_do_primeiro_registro: 2021-02-17, S1|91-93
- commits: 4381c6b (2021-03-02) → e75f608 (2021-03-04)
- documento: S1|88-93
- motivo: "aí a gente reinventa sessão em cima de jwt. o Sanctum resolve: token opaco guardado no banco, revogar é apagar a linha" (S1|91)
- alternativas: "pensei em JWT com tymon/jwt-auth" (S1|88); "blacklist no cache, ou token curto com refresh" (S1|90)
- desfeita_ou_alterada: nao
- divergencia: nao

## D07 — Guardar anexos no S3 e entregá-los por URL pré-assinada

- data_do_primeiro_registro: 2021-08-10, S1|121 e commit 72295a3
- commits: 72295a3 (2021-08-10) → 1eec607 (2021-08-11) → 220dd2e (2021-08-12)
- documento: S1|113-134
- motivo: "upload caiu numa instância e o download na outra" (S1|116); "o arquivo nunca fica público" (S1|121)
- alternativas: NAO REGISTRADO
- desfeita_ou_alterada: nao
- divergencia: nao

## D08 — Guardar as sessões no Redis

- data_do_primeiro_registro: 2021-08-10, S1|122; o commit é 4e96d46 (2021-08-17)
- commits: 4e96d46 (2021-08-17)
- documento: S1|117-126
- motivo: "trocou de instância, perdeu a sessão" (S1|118)
- alternativas: NAO REGISTRADO
- desfeita_ou_alterada: nao
- divergencia: nao

## D09 — Criptografar CPF e notas clínicas e criar `cpf_hash` para a busca

- data_do_primeiro_registro: 2022-05-03, E1|16-17 (orientação da DPO); o primeiro commit é 1be1d22 (2022-05-10)
- commits: 1be1d22 (2022-05-10) → 98ff77d (2022-05-12) → 1896d92 (2022-05-17)
- documento: E1|16-26; A2|66-72
- motivo: "qualquer pessoa ou rotina com acesso ao banco, ou uma consulta mal escrita que traga registros de outra clínica, enxerga os dados em texto claro. Com tudo numa base só, é exatamente esse cenário que precisamos reduzir" (E1|20)
- alternativas: "Não recomendo fazer as duas coisas ao mesmo tempo" (E1|26)
- desfeita_ou_alterada: nao; os casts e o `cpf_hash` estão em produção desde 17/05 (A2|72)
- divergencia: nao

## D10 — Unificar as clínicas num schema único com `tenant_id` e escopo global

- data_do_primeiro_registro: 2022-05-20, A2|55 (a unificação já era avaliada em E1|14, de 2022-05-03, mas a escolha é registrada na ata)
- commits: 396964c (2022-06-07) → e75b0d0 (2022-06-08) → 08fab1a (2022-06-09) → f60eb60 (2022-06-14) → f61f605 (2022-06-21) → 827b1b7 (2022-06-28)
- documento: A2|10-62; E1|14-26; P1|11-13 e P1|57-59
- motivo: "A migration passa a rodar uma vez só, independentemente do número de clínicas, e o deploy deixa de ter estado misto: ou a tabela tem a coluna nova para todo mundo, ou não tem para ninguém" (A2|55)
- alternativas: "Manter um schema por clínica, rodando as migrations em paralelo por schema" (A2|23) — "Só reduz o tempo; não muda a natureza do problema" (A2|27); "Um banco por clínica" (A2|29) — "Piora o problema de migração" (A2|33); "Schema único com Row Level Security (RLS) do Postgres" (A2|35) — "conflita com o pool de conexões" (A2|41) e "ninguém do time domina RLS" (A2|42)
- desfeita_ou_alterada: nao; substitui a decisão D02 (827b1b7 remove o schema por clínica)
- divergencia: sim: S2|103 diz "a unificação do banco foi pra economizar no RDS" (e S2|104: "sim, a conta caiu bastante depois disso"), enquanto A2|62 diz "**Não foi motivo da escolha**; Rafael pediu para não vender a mudança internamente como economia, porque o motivo é o deploy"

## D11 — Adotar Laravel Scout + Meilisearch na busca de pacientes (PoC)

- data_do_primeiro_registro: 2023-05-09, S2|66-72
- commits: a08461f (2023-05-16) → 0494bd3 (2023-05-16) → 8629f57 (2023-05-18)
- documento: S2|65-81
- motivo: "as clínicas grandes reclamam da busca de pacientes: se a recepção digita o nome com erro ou sem acento não acha" (S2|65)
- alternativas: "a busca de hoje no banco dá conta, e se precisar dá pra melhorar o filtro por nome" (S2|78)
- desfeita_ou_alterada: sim: a9de541, 307e564 e c99efbb (2023-06-06) revertem a indexação, o meilisearch do compose e a PoC; "resultado do teste da busca: não compensou" (S2|76) e "é mais um serviço pra manter (índice, reindexação quando falha, backup, alerta), e pro volume atual a diferença foi pequena" (S2|77)
- divergencia: nao

## D12 — Tornar o WhatsApp o canal principal dos lembretes, com fallback para SMS

- data_do_primeiro_registro: 2023-09-12, S2|85-86 (commit 16d93d2 no mesmo dia; o canal WhatsApp tem commit 174d1ba em 2023-09-05)
- commits: 174d1ba (2023-09-05) → e1dc55f (2023-09-06) → 16d93d2 (2023-09-12)
- documento: S2|85-101
- motivo: "é caro por mensagem e paciente lê muito menos que whatsapp" (S2|94)
- alternativas: "por que não ficamos só no SMS, já que funcionava?" (S2|93)
- desfeita_ou_alterada: nao
- divergencia: nao

## D13 — Usar a Cloud API da Meta diretamente, sem BSP

- data_do_primeiro_registro: 2023-09-05, commit 174d1ba; a justificativa é registrada em S2|96-97 (2023-09-12)
- commits: 174d1ba (2023-09-05)
- documento: S2|95-98
- motivo: "olhamos dois BSPs. cobram por mensagem em cima do que a meta já cobra, e seria mais um intermediário guardando dado de paciente" (S2|96); "a Cloud API direta ficou simples: template aprovado no gerenciador da Meta e uma chamada HTTP por lembrete" (S2|97)
- alternativas: "por que direto na Cloud API da Meta e não num BSP?" (S2|95)
- desfeita_ou_alterada: nao
- divergencia: nao

## D14 — Migrar a infraestrutura da VPS para AWS (RDS, ElastiCache, aplicação e worker)

- data_do_primeiro_registro: 2021-06-07, S1|105
- commits: nenhum commit registra a migração em si; cad4e26 (2021-06-08) remove o script de deploy da VPS
- documento: S1|105; P1|27-30
- motivo: NAO REGISTRADO
- alternativas: NAO REGISTRADO
- desfeita_ou_alterada: nao
- divergencia: nao

## Sem evidência suficiente

- D1|69 projeta "App do paciente em React Native, consumindo uma API GraphQL": não há commit de GraphQL no histórico; a API do app que existe é REST `/api/v1` (S1|83).
- D1|70 projeta "Separar a agenda num microsserviço em 2020": não há commit nem outro documento que registre essa separação; o que existe é a extração da disponibilidade para um serviço (e3b2252, 2025-01-21), sem registro de microsserviço.
`````

## Comparação com o censo (feita na S003)

O passe recebeu só as fontes (histórico de 161 commits e os sete rastros com número de linha), nunca o censo. A resposta foi conferida por comando: 40 citações com aspas e linha, nenhuma divergente do texto citado; 86 referências de linha, nenhuma fora do arquivo; 43 hashes, todos existentes.

| Item do SubQ | No censo | Disposição |
|---|---|---|
| D01 monólito Blade | C01 | coincide |
| D02 schema por clínica | C02 | coincide; o SubQ transcreveu como motivo a razão de descartar a alternativa (A1:60); o censo adota A1:55 e D1:28 como motivo e A1:59-60 como alternativa |
| D03 fila Redis | C08 | coincide na decisão; o SubQ não lista o desenho de 2019 (C03) como decisão própria; o censo mantém C03 como ADR substituída |
| D04 interface `CanalLembrete` | C10 e C09 | o SubQ funde SMS e interface; o censo mantém duas ADRs |
| D05 API versionada | C11 | coincide |
| D06 Sanctum | C12 | coincide |
| D07 anexos no S3 | C16 | coincide; alternativas Needs Input nos dois |
| D08 sessões no Redis | C17 | coincide |
| D09 criptografia | C18 | coincide, com um erro de rótulo (abaixo) |
| D10 unificação | C19 | coincide, inclusive na divergência; o SubQ indica 2022-05-20 como primeiro registro e o censo a ação do postmortem de 2022-04-14; a data da ADR (2022-05-20) está dentro das duas janelas |
| D11 Scout e Meilisearch | C21 | rejeitado como ADR pelos 3 Es (não é estável); mantido na lista de descartados |
| D12 WhatsApp principal | C22 | coincide |
| D13 Cloud API sem BSP | parte de C22 | aceito: o censo passou a separar ADR-015 e ADR-016 |
| D14 migração para AWS | C13 | coincide (motivo Needs Input nos dois); o SubQ afirma que nenhum commit registra a migração; `69b2887` (2021-05-11) é o primeiro registro; corrigido |
| "Sem evidência suficiente": GraphQL e microsserviço de D1:69-70 | seção 6, item 2 | coincide: são planos de 2019, não decisões |
| não listado pelo SubQ | C03, C04, C05, C06, C07, C14, C15, C20, C23, C24, C25, C26 | só no censo: C03 e C06 viram ADR; os outros onze ficam descartados |

Os 14 itens correspondem a candidatos do censo. Em 10 a granularidade é a mesma; em 4 difere (D03, D04, D11 e D13).

Erros do SubQ que a comparação pegou:

1. D09 lista como "alternativa" a frase de E1:26 ("Não recomendo fazer as duas coisas ao mesmo tempo"), que é uma condição de ordem. Evidência: leitura de E1:25-26. Correção: a ADR-013 registra a condição à parte, e a alternativa é a criptografia em repouso (E1:19).
2. D03 dá como "motivo" da fila a frase de S1:25, que é a rejeição do driver `database`. Evidência: S1:12-16 registram o problema que motivou a mudança; S1:24-28 são a comparação entre drivers. Correção: motivo igual ao problema; S1:24-28 entram como alternativas.
3. D14 afirma que "nenhum commit registra a migração em si". Evidência: `git show 69b2887` (2021-05-11) ajusta `TrustProxies` e o log para rodar atrás do balanceador. Correção: a ADR-010 cita `69b2887` como primeiro registro.
