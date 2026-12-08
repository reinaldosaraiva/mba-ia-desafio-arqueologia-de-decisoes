# P001-S004 Results

**Verdict:** PASS
**Date:** 2026-12-08
**Status:** COMPLETE
**Session:** P001-S004 - ADRs em formato MADR, com relações e checagem das evidências
**Commit:** `7d20fb3` (docs(adrs): ADRs 001 a 016 reconstruídas das fontes) e `3ddec3f` (docs(plans): fecha a S004 e escreve a S005); as ferramentas entraram antes, em `fbaf408`
**Reentry mode:** legacy-2.x

## Evidence Inventory (complete before drafting outcomes)

| Category | Source and scope checked | Evidence / resolution |
|----------|--------------------------|-----------------------|
| Failures and open issues | `python3 plans/tools/checar_evidencias.py docs/adrs/ADR-*.md` | 53 hashes distintos, 53 caminhos distintos, 178 citações literais, 0 problema. |
| Failures and open issues | `bash plans/tools/verificar_entrega.sh adrs` | 0 falha: nomes, numeração, metadados, seções, hashes, caminhos, datas nas janelas, relações nos dois lados e Needs Input onde previsto. |
| Unknown, unverified, or pending | `mas-validate --validator subq` depois das correções | Não foi rodado de novo. O veredito PASS sem P0 é do texto anterior às oito correções de P2; as correções passaram nos dois verificadores locais. |
| Unknown, unverified, or pending | Jev nesta sessão | Não usado. A cota do trecho autorizado tinha sido consumida na S003, e não está claro se a aprovação da lista abre rodada nova. |
| Counterevidence or contradiction | Achados do validador cruzado (SubQ): 8 de P2 | Todos conferidos nas fontes e aceitos; corrigidos na mesma sessão (seção Disposition). |
| Unknown, unverified, or pending | Exclusão de C21 (Scout e Meilisearch) | Mantém o risco declarado na S003. |

## Summary

A S004 escreveu as 16 ADRs em `docs/adrs/`, na branch de trabalho, com uma decisão cada, evidências conferidas por comando e Needs Input onde a fonte não responde. O validador cruzado deu PASS sem P0, com 8 achados de P2, todos corrigidos. Veredito PASS. Destrava a S005 (índice).

## What Changed

### New files

1. `docs/adrs/ADR-001-monolito-laravel-com-telas-em-blade.md`
2. `docs/adrs/ADR-002-isolamento-por-schema-postgresql-por-clinica.md`
3. `docs/adrs/ADR-003-lembretes-por-e-mail-em-comando-agendado-sincrono.md`
4. `docs/adrs/ADR-004-implantacao-numa-vps-unica.md`
5. `docs/adrs/ADR-005-fila-no-redis-com-worker-dedicado-para-os-lembretes.md`
6. `docs/adrs/ADR-006-sms-pelo-twilio-como-canal-de-lembrete.md`
7. `docs/adrs/ADR-007-interface-canallembrete-para-os-canais-de-lembrete.md`
8. `docs/adrs/ADR-008-api-rest-versionada-na-url.md`
9. `docs/adrs/ADR-009-token-opaco-do-sanctum-na-api.md`
10. `docs/adrs/ADR-010-migracao-da-vps-para-a-aws.md`
11. `docs/adrs/ADR-011-anexos-no-s3-com-url-temporaria.md`
12. `docs/adrs/ADR-012-sessoes-no-redis.md`
13. `docs/adrs/ADR-013-criptografia-de-cpf-e-notas-clinicas-com-hash-de-busca.md`
14. `docs/adrs/ADR-014-schema-unico-com-tenant-id-e-escopo-global.md`
15. `docs/adrs/ADR-015-canal-whatsapp-pela-cloud-api-da-meta-sem-bsp.md`
16. `docs/adrs/ADR-016-whatsapp-como-canal-principal-com-sms-de-fallback.md`
17. `plans/archive/P001-S005.md`
18. `plans/tools/verificar_entrega.sh`, `plans/tools/verificar_entrega.py`, `plans/tools/janelas.tsv`

### Updated files

1. `plans/tools/checar_evidencias.py` - citações por caminho e linha, a forma usada nas ADRs
2. `plans/archive/P001-S003-results.md` - hash do commit da S003 registrado
3. `plans/archive/P001-design-contract.md` - marcador `(planned S004)` do verificador resolvido
4. `plans/archive/P001.md`, `plans/INDEX.md`, `plans/CURRENT.md` - quadro atualizado
5. `plans/state_processo.md` - iteração 5, despacho D3 e erros 6 a 9

### Cascading authorship triggered

1. `plans/archive/P001-S005.md` - status READY

## What Passed

| # | Criterion | Status |
|---|-----------|--------|
| 1 | 16 arquivos no padrão, de 001 a 016, em ordem de data | PASS |
| 2 | Status, data e as cinco seções em todas | PASS |
| 3 | Hash e caminho por ADR; toda citação literal conferida | PASS |
| 4 | Relações nos dois lados; substituídas com status Superseded | PASS |
| 5 | Needs Input onde falta fonte; divergência da ADR-014 registrada | PASS |
| 6 | `verificar_entrega.sh` com código 0 | PASS |
| 7 | `mas-validate --validator subq` rodado; sem P0 nem P1; P2 corrigidos | PASS |
| 8 | Resultados com veredito no topo | PASS |
| 9 | Commits escopados; hash registrado no closeout da S005 | PASS |

## What Failed Or Is Open

1. A validação cruzada não foi repetida depois das correções (só P2).
2. Jev não consultado nesta sessão, por limite de cota.
3. A data de ADR-010 e de ADR-015 continua sendo a mais frágil do conjunto, com Needs Input na própria ADR.

## Decisions Approved at Closeout

1. Lista final de 16 ADRs: "aprovo" (2026-12-08).

## Validation

1. `python3 plans/tools/checar_evidencias.py docs/adrs/ADR-*.md`: 178 citações, 0 problema.
2. `bash plans/tools/verificar_entrega.sh adrs`: 0 falha.
3. `mas-validate "..." --validator subq --writer zai`: "provider-diversity OK", veredito PASS sem P0, 8 achados de P2; 32.253 tokens; US$ 0,00895 reportados pelo launcher.
4. `bash ~/.claude/skills/reentry/scripts/check_plans_consistency.sh .`: ver "Closeout Actions Performed".
5. Modelo de referência conferido no repositório do plugin do curso (cabeçalho com Status, Date e relações; marcação de lacuna), com os desvios que o enunciado pede.

## Delegação (modelo)

| Passo | Modelo | Papel | Tokens aprox. | Correções de grounding |
|-------|--------|-------|---------------|------------------------|
| Validação cruzada das 16 ADRs | subq-savant-1.4 (por `mas-validate`) | validador read-only, provider distinto do escritor | 32.253 | **8** (todos os P2, aceitos e corrigidos) |

**Total correções de grounding nesta rodada:** 8 (sinal de qualidade → ADR-0013).

## Disposition (findings & asks)

Achados do validador cruzado, um por linha:

1. ADR-002, frase sobre a observação de Rafael sem citação — fixed: citada a linha 62 da ata.
2. ADR-003, "um dia antes do commit" sem data explícita — fixed: datas 2019-06-03 e 2019-06-04 escritas.
3. ADR-012, data e "no mesmo dia" sem fonte — fixed: data das mensagens (2021-08-10) escrita e ligação com a segunda instância.
4. ADR-012, mudança de cache no mesmo commit sem decisão registrada — fixed: Needs Input acrescentado.
5. ADR-013, "no dia seguinte" sem a data da resposta — fixed: linha 47 do e-mail citada (2022-05-04).
6. ADR-010, relação com ADR-011 e ADR-012 só no corpo — fixed: `relates to` nos três cabeçalhos, com a fonte no corpo (linhas 113 a 122 do #arquitetura).
7. ADR-016, remoção do canal de e-mail classificada como consequência — fixed: passou a desdobramento posterior, fora das consequências.
8. ADR-008, regra da `/api/v2` sem citação — fixed: frase de S1:84 citada.

Achados meus, pegos pelas minhas checagens:

9. ADR-007, frase transcrita com maiúscula onde o rastro tem minúscula — fixed pela checagem de citações.
10. ADR-014, nota do LEIA-ME citada como linha 16 — fixed: é a linha 15.
11. ADR-009, `tymon/jwt-auth` entre crases tratado como caminho — fixed: sem crases.

## Evidence Paths

1. `docs/adrs/` (16 arquivos)
2. `plans/tools/verificar_entrega.py`
3. `plans/tools/checar_evidencias.py`
4. `plans/state_decisoes.md` (seção 2B)
5. `plans/state_processo.md`

## Open Points

1. A S005 gera o índice a partir dos metadados das ADRs.
2. A S006 descreve no HLD o cache em Redis e a pipeline de deploy, que não têm ADR própria.

## Deviations / Notes

1. As ADRs vão em commit próprio, só com `docs/adrs/`, para a `main` recebê-las por cherry-pick; os artefatos de `plans/` vão em commit à parte.
2. Formato: metadados em linhas com negrito logo abaixo do título, como no modelo do plugin do curso, sem YAML front matter; seções com títulos em português, que o enunciado admite; uma seção a mais, "Evidências", para cumprir a regra de citar commit, arquivo e rastro.
3. O validador cruzado rodou antes das correções e não foi repetido: não havia P0 nem P1.
4. No verificador, `relates to` e `depends on` exigem que o outro lado nomeie a ADR por qualquer termo; `supersedes` e `amends` exigem o termo inverso exato.
5. Três relações foram acrescentadas a pedido do validador: ADR-010 com ADR-011 e ADR-012.
6. O subagente `code-reviewer` não foi invocado; a revisão independente foi a do `mas-validate`, em provider distinto.
7. `gitleaks` rodou antes de cada commit, sem achado.

## Closeout Actions Performed

1. wrote this file with verdict at top
2. mapped verdict to canonical status: PASS -> COMPLETE
3. created `plans/archive/P001-S005.md` (cascading authorship unlocked by PASS)
4. journal 3.3: not applicable (legacy 2.x)
5. legacy 2.x: updated the master-plan row, `plans/INDEX.md`, and `plans/CURRENT.md`
6. validated consistency with `check_plans_consistency.sh`
7. no lock was held
8. scoped git commits: feitos em seguida; hashes registrados no closeout da S005
