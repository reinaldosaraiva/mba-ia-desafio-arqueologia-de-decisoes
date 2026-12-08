#!/usr/bin/env python3
"""Confere, em arquivos Markdown, cada hash de commit, cada caminho de repositório e
cada citação de rastro.

Uso: python3 plans/tools/checar_evidencias.py <arquivo.md> [<arquivo.md> ...]

Regras (contrato de desenho de P001, §17 R3 e R4):
- hash: token de 7 caracteres hexadecimais; precisa existir como commit
  (`git cat-file -e <hash>^{commit}`).
- caminho: token entre crases cujo primeiro segmento é um arquivo ou pasta que já
  existiu no repo (cabeça da `main`). Precisa existir no HEAD ou em algum commit da
  `main`. Caminho em `plans/` que ainda não existe no disco vira aviso, não erro:
  é artefato de trabalho coberto pelo checador do Reentry. Caminho nas superfícies de
  entrega (`docs/adrs/`, `docs/HLD.md`, `docs/c4/`) é conferido no disco, porque nasce
  ali antes de ir para a `main`; se ainda não existe, vira aviso.
- citação de rastro, duas formas, sempre com o texto literal entre aspas “...” ou "..."
  depois de um travessão:
    1. `SIGLA:LINHA` ou `SIGLA:A-B`, siglas A1, A2, E1, S1, S2, D1 e P1;
    2. `caminho/do/rastro.md:LINHA` ou `caminho/do/rastro.md:A-B`.
  O trecho citado precisa aparecer dentro das linhas informadas do rastro.

Sai com código 0 se nada falhar, 1 se algum problema for encontrado e 2 sem argumentos.
"""
import os
import re
import subprocess
import sys

RASTROS = {
    "A1": "contexto/atas/2019-04-02-kickoff-tecnico.md",
    "A2": "contexto/atas/2022-05-20-reuniao-tenancy.md",
    "E1": "contexto/emails/2022-05-03-dpo-criptografia.md",
    "S1": "contexto/slack/arquitetura.md",
    "S2": "contexto/slack/geral.md",
    "D1": "docs/ARQUITETURA.md",
    "P1": "docs/postmortems/2022-04-12-deploy-travado.md",
}
HASH_RE = re.compile(r"(?<![0-9A-Za-z_])([0-9a-f]{7})(?![0-9A-Za-z_])")
PATH_RE = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+")
POS_CIT = r":(\d+)(?:-(\d+))?\s*(?:\([^)\n]*\))?\s*[—–-]\s*[“\"](.+?)[”\"](?!\w)"
CITACAO_SIGLA_RE = re.compile(r"(?<![A-Za-z0-9_])({0}){1}".format("|".join(RASTROS), POS_CIT))
CITACAO_CAMINHO_RE = re.compile(
    r"`((?:contexto|docs)/[A-Za-z0-9_./-]+\.md):(\d+)(?:-(\d+))?`\s*(?:\([^)\n]*\))?\s*[—–-]\s*[“\"](.+?)[”\"](?!\w)"
)


def run(*args):
    return subprocess.run(args, capture_output=True, text=True)


def cabecas_do_repo():
    saida = run("git", "log", "main", "--name-only", "--format=").stdout
    nomes = {linha.split("/", 1)[0] for linha in saida.split("\n") if linha.strip()}
    nomes |= {n for n in os.listdir(".") if n != ".git"}
    return nomes


def caminho_existe(path):
    if run("git", "cat-file", "-e", "HEAD:" + path).returncode == 0:
        return True
    return bool(run("git", "log", "main", "--oneline", "--", path).stdout.strip())


def normalizar(texto):
    return re.sub(r"\s+", " ", texto).strip()


def linhas_do_rastro(caminho, cache):
    if caminho not in cache:
        cache[caminho] = open(caminho, encoding="utf-8").read().split("\n")
    return cache[caminho]


def main(arquivos):
    cabecas = cabecas_do_repo()
    problemas, avisos = [], []
    totais = {"hash": set(), "caminho": set(), "citacao": 0}
    cache = {}

    def confere(caminho, a, b, cita, arq):
        totais["citacao"] += 1
        linhas = linhas_do_rastro(caminho, cache)
        ini, fim = int(a), int(b or a)
        trecho = normalizar(" ".join(linhas[ini - 1 : fim]))
        if normalizar(cita) not in trecho:
            problemas.append(
                "%s: citação não encontrada em %s:%s: %r"
                % (arq, caminho, a if not b else a + "-" + b, cita)
            )

    for arq in arquivos:
        texto = open(arq, encoding="utf-8").read()
        for h in sorted(set(HASH_RE.findall(texto))):
            totais["hash"].add(h)
            if run("git", "cat-file", "-e", h + "^{commit}").returncode != 0:
                problemas.append("%s: hash inexistente: %s" % (arq, h))
        for token in re.findall(r"`([^`\n]+)`", texto):
            if not PATH_RE.fullmatch(token) or token.endswith("/"):
                continue
            if re.search(r"[\\*<>{}]|(\.\.\.)", token) or token.split("/", 1)[0] not in cabecas:
                continue
            totais["caminho"].add(token)
            if token.startswith("plans/"):
                if not os.path.isfile(token):
                    avisos.append(
                        "%s: caminho de plans/ ainda inexistente no disco: %s" % (arq, token)
                    )
            elif token.startswith("docs/adrs/") or token.startswith("docs/c4/") or token == "docs/HLD.md":
                # superfície de entrega: o arquivo nasce no disco antes de ir para a main
                if not os.path.isfile(token):
                    avisos.append("%s: entrega ainda inexistente no disco: %s" % (arq, token))
            elif not caminho_existe(token):
                problemas.append("%s: caminho inexistente no HEAD e na main: %s" % (arq, token))
        for sigla, a, b, cita in CITACAO_SIGLA_RE.findall(texto):
            confere(RASTROS[sigla], a, b, cita, arq)
        for caminho, a, b, cita in CITACAO_CAMINHO_RE.findall(texto):
            if not os.path.isfile(caminho):
                problemas.append("%s: rastro inexistente: %s" % (arq, caminho))
                continue
            confere(caminho, a, b, cita, arq)
    print(
        "hashes distintos: %d | caminhos distintos: %d | citações de rastro conferidas: %d"
        % (len(totais["hash"]), len(totais["caminho"]), totais["citacao"])
    )
    for a in avisos:
        print("AVISO:", a)
    for p in problemas:
        print("PROBLEMA:", p)
    print("arquivos: %d | problemas: %d | avisos: %d" % (len(arquivos), len(problemas), len(avisos)))
    return 1 if problemas else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
