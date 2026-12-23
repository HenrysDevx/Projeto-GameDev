#!/usr/bin/env python3
"""Junta o projeto dividido do GDevelop num arquivo único.

O GDevelop 5 grava projetos grandes em formato dividido: o arquivo
principal guarda referências `__REFERENCE_TO_SPLIT_OBJECT` e cada cena,
evento externo e extensão fica num `.json` próprio. O editor resolve
isso sozinho, mas as ferramentas de linha de comando — `gdexport`, por
exemplo — esperam um arquivo só.

Este script resolve as referências e grava `game.json` na raiz do
projeto. O arquivo é gerado, não versionado.

Uso:
    python3 tools/juntar_projeto.py [raiz_do_projeto]
"""

import json
import os
import sys

PRINCIPAL = "ProjetoGameDEv4.json"
SAIDA = "game.json"


def resolver(no, raiz):
    """Troca cada referência pelo conteúdo do arquivo correspondente."""
    if isinstance(no, dict):
        if no.get("__REFERENCE_TO_SPLIT_OBJECT"):
            relativo = no["referenceTo"].lstrip("/")
            caminho = os.path.join(raiz, relativo + ".json")
            if not os.path.exists(caminho):
                raise SystemExit(f"referência quebrada: {caminho}")
            with open(caminho, encoding="utf-8") as arquivo:
                return resolver(json.load(arquivo), raiz)
        return {chave: resolver(valor, raiz) for chave, valor in no.items()}
    if isinstance(no, list):
        return [resolver(item, raiz) for item in no]
    return no


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    principal = os.path.join(raiz, PRINCIPAL)
    if not os.path.exists(principal):
        raise SystemExit(f"não encontrei {principal}")

    with open(principal, encoding="utf-8") as arquivo:
        projeto = json.load(arquivo)

    inteiro = resolver(projeto, raiz)

    destino = os.path.join(raiz, SAIDA)
    with open(destino, "w", encoding="utf-8") as arquivo:
        json.dump(inteiro, arquivo, ensure_ascii=False)

    recursos = inteiro.get("resources", {}).get("resources", [])
    print(f"cenas: {len(inteiro.get('layouts', []))}")
    print(f"eventos externos: {len(inteiro.get('externalEvents', []))}")
    print(f"extensões: {len(inteiro.get('eventsFunctionsExtensions', []))}")
    print(f"recursos: {len(recursos)}")
    print(f"gravado: {destino}")


if __name__ == "__main__":
    main()
