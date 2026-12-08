#!/usr/bin/env python3
"""Verificação mecânica da entrega do P001.

Uso: python3 plans/tools/verificar_entrega.py [adrs|indice|hld|c4|tudo]

Cada modo roda as checagens do enunciado que dão para fazer por comando e imprime
PASS ou FALHA por item. Sai com código 0 só se nada falhar.
"""
import glob
import os
import re
import subprocess
import sys

ADRS = "docs/adrs"
STATUS = ("Proposed", "Accepted", "Rejected", "Deprecated", "Superseded")
STATUS_TRADUZIDOS = (
    "Aceit", "Propost", "Rejeitad", "Substituíd", "Deprecad", "Obsolet",
    "NEEDS INPUT", "[PRECISA", "Necessita entrada",
)
SECOES = (
    "## Contexto",
    "## Opções consideradas",
    "## Decisão",
    "## Consequências positivas",
    "## Consequências negativas",
)
SECOES_HLD = (
    "## Objetivo técnico",
    "## Arquitetura geral",
    "## Componentes",
    "## Fluxo de requisição",
    "## Modelo de dados",
    "## Interfaces públicas",
    "## Escalabilidade",
    "## Segurança",
    "## Observabilidade",
    "## Riscos",
)
RELACOES = ("supersedes", "superseded by", "amends", "amended by", "depends on", "relates to")
INVERSA = {
    "supersedes": "superseded by",
    "superseded by": "supersedes",
    "amends": "amended by",
    "amended by": "amends",
}
TERMO_NORMALIZADO = {"superseded by": "supersedes", "amended by": "amends"}
NOME_RE = re.compile(r"^ADR-(\d{3})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
HASH_RE = re.compile(r"(?<![0-9A-Za-z_])([0-9a-f]{7})(?![0-9A-Za-z_])")
REL_LINHA_RE = re.compile(
    r"^- \*\*({0}):\*\* (.+)$".format("|".join(re.escape(r) for r in RELACOES)), re.M
)
LINK_RE = re.compile(r"\[ADR-(\d{3})[^\]]*\]\(([^)]+\.md)\)")
CAMINHO_RE = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+")


def run(*args):
    return subprocess.run(args, capture_output=True, text=True)


falhas = []


def checa(ok, etiqueta, detalhe=""):
    print(("PASS  " if ok else "FALHA ") + etiqueta + ((" — " + detalhe) if detalhe and not ok else ""))
    if not ok:
        falhas.append(etiqueta)


def data_commit(hash_):
    return run("git", "show", "-s", "--format=%ad", "--date=short", hash_).stdout.strip()


def datas_de_rastro(caminho, linha):
    """Datas que um rastro dá para a linha citada: data da mensagem, do encontro ou do documento."""
    linhas = open(caminho, encoding="utf-8").read().split("\n")
    texto = linhas[linha - 1] if linha - 1 < len(linhas) else ""
    m = re.match(r"^\[(\d{4}-\d{2}-\d{2}) ", texto)
    if m:
        return {m.group(1)}
    for i in range(linha - 1, -1, -1):
        m = re.search(r"\*\*Data(?: do documento)?:\*\*\s*(\d{4}-\d{2}-\d{2})", linhas[i])
        if m:
            return {m.group(1)}
    return set()


def ler(caminho):
    return open(caminho, encoding="utf-8").read()


def arquivos_por_numero():
    saida = {}
    for arq in sorted(glob.glob(os.path.join(ADRS, "ADR-*.md"))):
        m = NOME_RE.match(os.path.basename(arq))
        if m:
            saida[int(m.group(1))] = arq
    return saida


def metadados(texto):
    ms = re.search(r"^- \*\*Status:\*\* (\w+)$", texto, re.M)
    md = re.search(r"^- \*\*Data:\*\* (\d{4}-\d{2}-\d{2})$", texto, re.M)
    mt = re.search(r"^# ADR-(\d{3}): (.+)$", texto, re.M)
    return (
        ms.group(1) if ms else None,
        md.group(1) if md else None,
        mt.group(2).strip() if mt else None,
    )


def relacoes(texto):
    saida = []
    for termo, alvos in REL_LINHA_RE.findall(texto):
        for alvo, arquivo in LINK_RE.findall(alvos):
            saida.append((termo, int(alvo), arquivo))
    return saida


def pares_dos_metadados(textos):
    pares = {}
    for n, texto in textos.items():
        for termo, alvo, _arquivo in relacoes(texto):
            chave = (min(n, alvo), max(n, alvo))
            pares.setdefault(chave, set()).add(TERMO_NORMALIZADO.get(termo, termo))
    return pares


def adrs(janelas):
    por_numero = arquivos_por_numero()
    arquivos = sorted(glob.glob(os.path.join(ADRS, "ADR-*.md")))
    numeros = sorted(por_numero)
    checa(len(arquivos) == len(numeros), "todo arquivo ADR-*.md de docs/adrs segue o padrão do nome")
    checa(8 <= len(numeros) <= 16, "quantidade de ADRs entre 8 e 16", str(len(numeros)))
    checa(numeros == list(range(1, len(numeros) + 1)), "numeração de 001 sem buracos", str(numeros))
    textos = {n: ler(a) for n, a in por_numero.items()}
    datas = []
    for n in sorted(textos):
        t = textos[n]
        status, data, titulo = metadados(t)
        checa(t.lstrip().startswith("# ADR-%03d:" % n), "ADR-%03d título com número" % n)
        checa(status in STATUS, "ADR-%03d status do curso nos metadados" % n)
        checa(bool(data), "ADR-%03d data AAAA-MM-DD nos metadados" % n)
        if data:
            datas.append((n, data))
        ruins = [p for p in STATUS_TRADUZIDOS if p in t]
        checa(not ruins, "ADR-%03d sem status nem marcação traduzidos" % n, ", ".join(ruins))
        for s in SECOES:
            checa(re.search(r"^" + re.escape(s) + r"\s*$", t, re.M) is not None, "ADR-%03d seção %s" % (n, s))
        hashes = sorted(set(HASH_RE.findall(t)))
        checa(len(hashes) >= 1, "ADR-%03d cita ao menos um hash" % n)
        ruins = [h for h in hashes if run("git", "cat-file", "-e", h + "^{commit}").returncode != 0]
        checa(not ruins, "ADR-%03d hashes existem no fork" % n, ", ".join(ruins))
        corte = t.find("## Evidências")
        if corte >= 0:
            fora = sorted(set(HASH_RE.findall(t[:corte])) - set(HASH_RE.findall(t[corte:])))
            checa(not fora, "ADR-%03d: todo hash do corpo está na lista de evidências" % n, ", ".join(fora))
        caminhos = [
            c for c in re.findall(r"`([^`\n]+)`", t)
            if CAMINHO_RE.fullmatch(c)
            and not c.startswith(("contexto/", "docs/ARQUITETURA", "docs/postmortems", "docs/adrs"))
        ]
        checa(len(caminhos) >= 1, "ADR-%03d cita ao menos um arquivo do repositório que não é rastro" % n)
        for c in caminhos:
            ok = run("git", "cat-file", "-e", "HEAD:" + c).returncode == 0 or bool(
                run("git", "log", "main", "--oneline", "--", c).stdout.strip()
            )
            checa(ok, "ADR-%03d caminho existe no HEAD ou na main" % n, c)
        if data:
            por_commit = [h for h in hashes if data_commit(h) == data]
            por_rastro = []
            for caminho, linha in re.findall(r"`((?:contexto|docs)/[A-Za-z0-9_./-]+\.md):(\d+)", t):
                if data in datas_de_rastro(caminho, int(linha)):
                    por_rastro.append("%s:%s" % (caminho, linha))
            checa(bool(por_commit or por_rastro), "ADR-%03d data coincide com commit ou rastro citado" % n, data)
            if n in janelas:
                ini, fim, precisa_ni = janelas[n]
                checa(ini <= data <= fim, "ADR-%03d data dentro da janela %s a %s" % (n, ini, fim))
                if precisa_ni:
                    checa("Needs Input" in t, "ADR-%03d traz a marcação Needs Input" % n)
    ordem = [d for _, d in sorted(datas)]
    checa(ordem == sorted(ordem), "numeração segue a ordem das datas", " -> ".join(ordem))
    for n in sorted(textos):
        for termo, alvo, arquivo in relacoes(textos[n]):
            checa(
                os.path.isfile(os.path.join(ADRS, arquivo)),
                "ADR-%03d link de %s aponta para arquivo existente" % (n, termo),
                arquivo,
            )
            if termo in INVERSA:
                inversa = INVERSA[termo]
                volta = [r for r in relacoes(textos.get(alvo, "")) if r[0] == inversa and r[1] == n]
                checa(bool(volta), "ADR-%03d registra %s ADR-%03d" % (alvo, inversa, n))
            else:
                # depends on e relates to: basta o outro lado nomear esta ADR por qualquer termo
                volta = [r for r in relacoes(textos.get(alvo, "")) if r[1] == n]
                checa(bool(volta), "ADR-%03d registra a relação com ADR-%03d" % (alvo, n))
            if termo == "superseded by":
                checa(metadados(textos[n])[0] == "Superseded", "ADR-%03d substituída tem status Superseded" % n)


def indice():
    caminho = os.path.join(ADRS, "README.md")
    checa(os.path.isfile(caminho), "docs/adrs/README.md existe")
    if not os.path.isfile(caminho):
        return
    t = ler(caminho)
    por_numero = arquivos_por_numero()
    textos = {n: ler(a) for n, a in por_numero.items()}
    # lista
    linhas = re.findall(
        r"^\| \[ADR-(\d{3})\]\(([^)]+)\) \| ([^|]+?) \| (\w+) \| (\d{4}-\d{2}-\d{2}) \|$", t, re.M
    )
    checa(len(linhas) == len(por_numero), "lista traz todas as ADRs", str(len(linhas)))
    lista_numeros = []
    for n, arquivo, titulo, status, data in linhas:
        n = int(n)
        lista_numeros.append(n)
        if n not in por_numero:
            checa(False, "lista aponta para ADR existente", arquivo)
            continue
        checa(arquivo == os.path.basename(por_numero[n]), "ADR-%03d link da lista correto" % n, arquivo)
        st, dt, tt = metadados(textos[n])
        checa(titulo.strip() == tt, "ADR-%03d título da lista igual ao da ADR" % n, titulo)
        checa(status == st, "ADR-%03d status da lista igual ao da ADR" % n, status)
        checa(data == dt, "ADR-%03d data da lista igual à da ADR" % n, data)
    checa(lista_numeros == sorted(por_numero), "lista em ordem de número")
    # linha do tempo
    tl = re.findall(r"^\| (\d{4}-\d{2}-\d{2}) \| \[ADR-(\d{3})\]\(([^)]+)\)", t, re.M)
    checa(len(tl) == len(por_numero), "linha do tempo traz todas as ADRs", str(len(tl)))
    checa([d for d, _n, _a in tl] == sorted(d for d, _n, _a in tl), "linha do tempo em ordem de data")
    for _d, n, arquivo in tl:
        n = int(n)
        checa(n in por_numero and arquivo == os.path.basename(por_numero[n]), "linha do tempo link correto", arquivo)
    # grafo Mermaid
    blocos = re.findall(r"```mermaid\n(.*?)```", t, re.S)
    checa(len(blocos) == 1, "um bloco Mermaid no índice", str(len(blocos)))
    if blocos:
        arestas = re.findall(r"ADR(\d{3})\s+(-->|---)\|([^|]+)\|\s+ADR(\d{3})", blocos[0])
        pares_mermaid = {}
        for a, _tipo, rotulo, b in arestas:
            a, b = int(a), int(b)
            pares_mermaid.setdefault((min(a, b), max(a, b)), set()).add(rotulo.strip())
        pares_meta = pares_dos_metadados(textos)
        so_meta = sorted(set(pares_meta) - set(pares_mermaid))
        so_mermaid = sorted(set(pares_mermaid) - set(pares_meta))
        checa(not so_meta, "toda relação dos metadados tem seta no Mermaid", str(so_meta))
        checa(not so_mermaid, "toda seta do Mermaid existe nos metadados", str(so_mermaid))
        for par, rotulos in sorted(pares_mermaid.items()):
            if par in pares_meta:
                ruins = sorted(r for r in rotulos if r not in pares_meta[par])
                checa(not ruins, "rótulos do par %s vêm dos metadados" % (par,), str(ruins))
    # candidatos descartados
    m = re.search(r"^## [^\n]*[Cc]andidatos[^\n]*\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    checa(bool(m), "seção de candidatos avaliados que não pediram ADR")
    if m:
        linhas_todas = m.group(1).split("\n")
        separador = re.compile(r"^\|[\s:\-|]+\|$")
        itens, cabecalhos = [], []
        for i, l in enumerate(linhas_todas):
            if not l.startswith("|") or separador.match(l):
                continue
            seguinte = linhas_todas[i + 1] if i + 1 < len(linhas_todas) else ""
            (cabecalhos if separador.match(seguinte) else itens).append(l)
        checa(len(itens) >= 4, "pelo menos 4 candidatos descartados listados", str(len(itens)))
        com_evidencia = [l for l in itens if HASH_RE.search(l) or re.search(r"(?:contexto|docs)/[^\s|`]+\.md:\d+", l)]
        checa(len(com_evidencia) == len(itens), "cada descartado tem evidência (hash ou rastro)", str(len(itens) - len(com_evidencia)))
        tres_es = [c for c in cabecalhos if all(e in c.lower() for e in ("estrutural", "evidente", "estável"))]
        checa(bool(cabecalhos) and len(tres_es) == len(cabecalhos), "cada tabela de descartados tem as três colunas dos 3 Es")


def hld():
    caminho = "docs/HLD.md"
    checa(os.path.isfile(caminho), "docs/HLD.md existe")
    if not os.path.isfile(caminho):
        return
    t = ler(caminho)
    for s in SECOES_HLD:
        checa(re.search(r"^" + re.escape(s) + r"\s*$", t, re.M) is not None, "HLD seção %s" % s)
    por_numero = arquivos_por_numero()
    textos = {n: ler(a) for n, a in por_numero.items()}
    links = re.findall(r"\[ADR-(\d{3})[^\]]*\]\(([^)]+)\)", t)
    linkados = set()
    for n, arquivo in links:
        n = int(n)
        alvo = os.path.normpath(os.path.join("docs", arquivo))
        checa(
            n in por_numero and alvo == por_numero[n],
            "HLD link de ADR correto",
            arquivo,
        )
        linkados.add(n)
    for n in sorted(por_numero):
        if metadados(textos[n])[0] == "Accepted":
            checa(n in linkados, "HLD linka a ADR vigente %03d" % n)
    atual = t.split("\n## Histórico", 1)[0]
    achados = sorted(e for e in EXTINTOS if e in atual)
    checa(not achados, "HLD não traz mecanismo extinto como atual", ", ".join(achados))


EXTINTOS = (
    "DefinirSchemaTenant", "TenantsMigrate", "tenants:migrate", "tenants:criar", "CriarTenant",
    "GerenciadorSchemas", "lembretes:enviar", "scripts/deploy.sh", "mailhog", "migrations/tenant",
    "EmailCanal", "Meilisearch", "Scout", "X-Clinica", "IdentificarTenantPorCabecalho", "clinica_<slug>",
    "SESSION_DRIVER=file", "VPS", "UnificarSchemas", "MigrarAnexosParaS3",
)
OBRIGATORIOS_C4 = {
    "c1": ("Equipe", "Paciente", "App do paciente", "Twilio", "WhatsApp", "Sentry"),
    "c2": ("Nginx", "Aplicação", "Worker", "Agendador", "PostgreSQL", "Redis"),
}


def c4():
    jar = os.environ.get("PLANTUML_JAR", os.path.expanduser("~/.cache/mas/plantuml/plantuml.jar"))
    arquivos = []
    for nivel in ("c1", "c2", "c3"):
        caminho = "docs/c4/horalis-%s.puml" % nivel
        checa(os.path.isfile(caminho), "existe %s" % caminho)
        if not os.path.isfile(caminho):
            continue
        arquivos.append(caminho)
        checa("!include <C4/" in ler(caminho), "%s usa a biblioteca C4" % caminho)
        texto = ler(caminho)
        achados = sorted(e for e in EXTINTOS if e in texto)
        checa(not achados, "%s sem mecanismo extinto" % caminho, ", ".join(achados))
        if nivel in OBRIGATORIOS_C4:
            faltam = [p for p in OBRIGATORIOS_C4[nivel] if p not in texto]
            checa(not faltam, "%s traz os elementos obrigatórios" % caminho, ", ".join(faltam))
        if nivel in ("c1", "c2"):
            checa("S3" in texto or "Armazenamento" in texto, "%s mostra o armazenamento de objetos" % caminho)
        if nivel == "c2":
            rels = [l for l in texto.split("\n") if l.strip().startswith("Rel(")]
            sem_tecnologia = [l for l in rels if l.count(",") < 3]
            checa(bool(rels) and not sem_tecnologia, "C2: toda relação diz a tecnologia ou o protocolo", str(len(sem_tecnologia)))
        if nivel == "c3":
            checa(len(re.findall(r"^\s*Component\(", texto, re.M)) >= 5, "C3 mostra os componentes da aplicação")
    if arquivos:
        candidatos = sorted(glob.glob(os.path.join(os.path.dirname(jar), "plantuml-*.jar")))
        candidatos = [c for c in candidatos if not re.search(r"(javadoc|sources|-asl-|-bsd-|-epl-|-gplv2-|-lgpl-|-mit-|-java8)", c)]
        if candidatos:
            jar = candidatos[0]
        checa(os.path.isfile(jar), "plantuml.jar disponível em %s (ou PLANTUML_JAR)" % jar)
        if os.path.isfile(jar):
            r = subprocess.run(["java", "-jar", jar, "-checkonly"] + arquivos, capture_output=True, text=True)
            checa(r.returncode == 0, "java -jar plantuml.jar -checkonly docs/c4/*.puml", (r.stderr or r.stdout)[-400:])


def links():
    """Todo link relativo das quatro superfícies de entrega aponta para um arquivo que existe."""
    arquivos = ["README.md", "docs/HLD.md", "docs/adrs/README.md"] + sorted(glob.glob("docs/adrs/ADR-*.md"))
    quebrados = []
    for arq in arquivos:
        if not os.path.isfile(arq):
            continue
        base = os.path.dirname(arq)
        for alvo in re.findall(r"\]\(([^)]+)\)", ler(arq)):
            alvo = alvo.split("#")[0].strip()
            if not alvo or re.match(r"^[a-z]+://|^mailto:", alvo):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(base, alvo))):
                quebrados.append("%s -> %s" % (arq, alvo))
    checa(not quebrados, "todo link relativo das entregas aponta para arquivo existente", "; ".join(quebrados[:5]))


def readme():
    caminho = "README.md"
    checa(os.path.isfile(caminho), "README.md da raiz existe")
    if not os.path.isfile(caminho):
        return
    t = ler(caminho)
    checa("## Ferramentas de IA e o papel de cada uma" in t, "README lista as ferramentas e o papel de cada uma")
    checa("## A ordem da investigação" in t, "README descreve como o trabalho foi organizado")
    checa("## Onde está cada parte e a ordem de leitura" in t, "README traz o mapa da entrega e a ordem de leitura")
    m = re.search(r"^## Prompts\n(.*?)(?=^## )", t, re.S | re.M)
    checa(bool(m), "README tem a seção de prompts")
    if m:
        blocos = re.findall(r"```text\n(.*?)\n```", m.group(1), re.S)
        checa(len(blocos) >= 2, "README mostra pelo menos 2 prompts em blocos de código", str(len(blocos)))
        fontes = [ler(f) for f in ("plans/state_prompt_verificador_cego.md", "plans/state_prompt_passe_subq.md") if os.path.isfile(f)]
        if fontes:
            for i, b in enumerate(blocos, 1):
                partes = [x for x in re.split(r"^\[\.\.\..*\.\.\.\]$", b, flags=re.M) if x.strip()]
                ok = all(any(x.strip() in f for f in fontes) for x in partes)
                checa(ok, "prompt %d do README é cópia exata de trecho guardado em plans/" % i)
        else:
            print("AVISO: prompts sem cópia em plans/ nesta árvore; conferência de verbatim pulada")
    e = re.search(r"^## Erros da IA que eu peguei\n(.*?)(?=^## )", t, re.S | re.M)
    checa(bool(e), "README tem a seção de erros da IA")
    if e:
        itens = re.findall(r"^\d+\. ", e.group(1), re.M)
        checa(len(itens) >= 2, "README descreve pelo menos 2 erros da IA", str(len(itens)))
        checa(
            e.group(1).count("**Evidência:**") >= 2 and e.group(1).count("**Correção:**") >= 2,
            "cada erro descrito traz a evidência e a correção",
        )


def janelas():
    saida = {}
    caminho = "plans/tools/janelas.tsv"
    if not os.path.isfile(caminho):
        return saida
    for linha in ler(caminho).split("\n"):
        if not linha.strip() or linha.startswith("#"):
            continue
        n, ini, fim, ni = linha.split("\t")
        saida[int(n)] = (ini, fim, ni == "sim")
    return saida


def main(modo):
    if modo in ("adrs", "tudo"):
        adrs(janelas())
    if modo in ("indice", "tudo"):
        indice()
    if modo in ("hld", "tudo"):
        hld()
    if modo in ("c4", "tudo"):
        c4()
    if modo in ("readme", "tudo"):
        readme()
    if modo in ("links", "tudo"):
        links()
    print("falhas: %d" % len(falhas))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "tudo"))
