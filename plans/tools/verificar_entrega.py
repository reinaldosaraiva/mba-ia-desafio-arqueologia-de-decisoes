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
    "Aceit", "Propost", "Rejeitad", "Substituíd", "Substituid", "Deprecad", "Obsolet",
    "NEEDS INPUT", "[PRECISA", "Necessita entrada",
)
SECOES = (
    "## Contexto",
    "## Opções consideradas",
    "## Decisão",
    "## Consequências positivas",
    "## Consequências negativas",
)
RELACOES = ("supersedes", "superseded by", "amends", "amended by", "depends on", "relates to")
INVERSA = {
    "supersedes": "superseded by",
    "superseded by": "supersedes",
    "amends": "amended by",
    "amended by": "amends",
    "depends on": None,
    "relates to": "relates to",
}
NOME_RE = re.compile(r"^ADR-(\d{3})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
HASH_RE = re.compile(r"(?<![0-9A-Za-z_])([0-9a-f]{7})(?![0-9A-Za-z_])")
REL_LINHA_RE = re.compile(r"^- \*\*({0}):\*\* (.+)$".format("|".join(re.escape(r) for r in RELACOES)), re.M)
LINK_RE = re.compile(r"\[ADR-(\d{3})[^\]]*\]\(([^)]+\.md)\)")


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


def ler_adr(caminho):
    return open(caminho, encoding="utf-8").read()


def relacoes(texto):
    saida = []
    for termo, alvos in REL_LINHA_RE.findall(texto):
        for alvo, arquivo in LINK_RE.findall(alvos):
            saida.append((termo, alvo, arquivo))
    return saida


def adrs(janelas):
    arquivos = sorted(glob.glob(os.path.join(ADRS, "ADR-*.md")))
    numeros = []
    datas = []
    por_numero = {}
    for arq in arquivos:
        nome = os.path.basename(arq)
        m = NOME_RE.match(nome)
        if not m:
            checa(False, "nome no padrão ADR-NNN-titulo-em-kebab-case", nome)
            continue
        numeros.append(int(m.group(1)))
        por_numero[int(m.group(1))] = arq
    checa(len(arquivos) == len(numeros), "todo arquivo ADR-*.md de docs/adrs segue o padrão do nome")
    checa(8 <= len(numeros) <= 16, "quantidade de ADRs entre 8 e 16", str(len(numeros)))
    checa(sorted(numeros) == list(range(1, len(numeros) + 1)), "numeração de 001 sem buracos", str(sorted(numeros)))
    textos = {n: ler_adr(a) for n, a in por_numero.items()}
    for n in sorted(textos):
        t = textos[n]
        nome = os.path.basename(por_numero[n])
        checa(t.lstrip().startswith("# ADR-%03d:" % n), "ADR-%03d título com número" % n, nome)
        ms = re.search(r"^- \*\*Status:\*\* (\w+)$", t, re.M)
        checa(bool(ms) and ms.group(1) in STATUS, "ADR-%03d status do curso nos metadados" % n)
        md = re.search(r"^- \*\*Data:\*\* (\d{4}-\d{2}-\d{2})$", t, re.M)
        checa(bool(md), "ADR-%03d data AAAA-MM-DD nos metadados" % n)
        if md:
            datas.append((n, md.group(1)))
        ruins = [p for p in STATUS_TRADUZIDOS if p in t]
        checa(not ruins, "ADR-%03d sem status nem marcação traduzidos" % n, ", ".join(ruins))
        for s in SECOES:
            checa(re.search(r"^" + re.escape(s) + r"\s*$", t, re.M) is not None, "ADR-%03d seção %s" % (n, s))
        hashes = sorted(set(HASH_RE.findall(t)))
        checa(len(hashes) >= 1, "ADR-%03d cita ao menos um hash" % n)
        ruins = [h for h in hashes if run("git", "cat-file", "-e", h + "^{commit}").returncode != 0]
        checa(not ruins, "ADR-%03d hashes existem no fork" % n, ", ".join(ruins))
        caminhos = [
            c for c in re.findall(r"`([^`\n]+)`", t)
            if re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+", c)
            and not c.startswith(("contexto/", "docs/ARQUITETURA", "docs/postmortems", "docs/adrs"))
        ]
        checa(len(caminhos) >= 1, "ADR-%03d cita ao menos um arquivo do repositório que não é rastro" % n)
        for c in caminhos:
            ok = run("git", "cat-file", "-e", "HEAD:" + c).returncode == 0 or bool(
                run("git", "log", "main", "--oneline", "--", c).stdout.strip()
            )
            checa(ok, "ADR-%03d caminho existe no HEAD ou na main" % n, c)
        # data sustentada por commit ou rastro citado
        if md:
            d = md.group(1)
            por_commit = [h for h in hashes if data_commit(h) == d]
            por_rastro = []
            for caminho, linha in re.findall(r"`((?:contexto|docs)/[A-Za-z0-9_./-]+\.md):(\d+)", t):
                if d in datas_de_rastro(caminho, int(linha)):
                    por_rastro.append("%s:%s" % (caminho, linha))
            checa(bool(por_commit or por_rastro), "ADR-%03d data coincide com commit ou rastro citado" % n, d)
            if n in janelas:
                ini, fim, precisa_ni = janelas[n]
                checa(ini <= d <= fim, "ADR-%03d data dentro da janela %s a %s" % (n, ini, fim))
                if precisa_ni:
                    checa("Needs Input" in t, "ADR-%03d traz a marcação Needs Input" % n)
    ordem = [d for _, d in sorted(datas)]
    checa(ordem == sorted(ordem), "numeração segue a ordem das datas", " -> ".join(ordem))
    # relações
    for n in sorted(textos):
        for termo, alvo, arquivo in relacoes(textos[n]):
            alvo_n = int(alvo)
            checa(os.path.isfile(os.path.join(ADRS, arquivo)), "ADR-%03d link de %s aponta para arquivo existente" % (n, termo), arquivo)
            inversa = INVERSA[termo]
            if inversa is None or termo == "relates to":
                # dependência e relação genérica: basta o outro lado nomear esta ADR por qualquer termo
                volta = [r for r in relacoes(textos.get(alvo_n, "")) if r[1] == "%03d" % n]
                checa(bool(volta), "ADR-%03d registra a relação com ADR-%03d" % (alvo_n, n))
            else:
                volta = [r for r in relacoes(textos.get(alvo_n, "")) if r[0] == inversa and r[1] == "%03d" % n]
                checa(bool(volta), "ADR-%03d registra %s ADR-%03d" % (alvo_n, inversa, n))
            if termo == "superseded by":
                ms = re.search(r"^- \*\*Status:\*\* (\w+)$", textos[n], re.M)
                checa(bool(ms) and ms.group(1) == "Superseded", "ADR-%03d substituída tem status Superseded" % n)


def janelas():
    saida = {}
    caminho = "plans/tools/janelas.tsv"
    if not os.path.isfile(caminho):
        return saida
    for linha in open(caminho, encoding="utf-8").read().split("\n"):
        if not linha.strip() or linha.startswith("#"):
            continue
        n, ini, fim, ni = linha.split("\t")
        saida[int(n)] = (ini, fim, ni == "sim")
    return saida


def main(modo):
    if modo in ("adrs", "tudo"):
        adrs(janelas())
    print("falhas: %d" % len(falhas))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "tudo"))
