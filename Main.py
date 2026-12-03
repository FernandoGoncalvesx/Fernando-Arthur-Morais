import os
from impasses import detectar_impasses


def validar_nome(nome, prefixo):
    numero = nome[1:]
    if (not nome.startswith(prefixo) or not numero.isascii()
            or not numero.isdecimal() or not 1 <= int(numero) <= 1024
            or str(int(numero)) != numero):
        raise ValueError(f"identificador inválido: {nome}")


def ler_entrada(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        linhas = arquivo.read().splitlines()
    if not linhas:
        raise ValueError("arquivo vazio")
    try:
        total_processos, total_recursos = map(int, linhas[0].split())
    except ValueError:
        raise ValueError("a primeira linha deve conter dois inteiros") from None
    if not (1 <= total_processos <= 1024 and 1 <= total_recursos <= 1024):
        raise ValueError("as quantidades devem estar entre 1 e 1024")
    while linhas and not linhas[-1].strip():
        linhas.pop()
    if len(linhas) != 1 + 2 * total_processos:
        raise ValueError("cada processo deve ter duas linhas")

    grafo = {}
    processos = set()
    recursos = set()
    donos = {}
    for indice in range(1, len(linhas), 2):
        alocados = linhas[indice].split()
        pedidos = linhas[indice + 1].split()
        if not alocados or not pedidos or alocados[0] != pedidos[0]:
            raise ValueError("a dupla de linhas deve identificar o mesmo processo")
        processo = alocados[0]
        validar_nome(processo, "P")
        if processo in processos:
            raise ValueError(f"processo repetido: {processo}")
        processos.add(processo)
        grafo.setdefault(processo, set())
        for nomes, alocacao in ((alocados[1:], True), (pedidos[1:], False)):
            for recurso in nomes:
                validar_nome(recurso, "R")
                recursos.add(recurso)
                grafo.setdefault(recurso, set())
                if alocacao:
                    if recurso in donos and donos[recurso] != processo:
                        raise ValueError(f"recurso alocado a mais de um processo: {recurso}")
                    donos[recurso] = processo
                    grafo[recurso].add(processo)
                else:
                    grafo[processo].add(recurso)
    if len(recursos) > total_recursos:
        raise ValueError("mais recursos citados do que a quantidade informada")
    return grafo


def main():
    print("Informe o caminho da pasta com os arquivos de teste:")
    caminho = input().strip().strip('"').strip("'")
    for numero in range(1, 11):
        nome = f"TESTE-{numero:02d}"
        entrada = os.path.join(caminho, f"{nome}.txt")
        saida = os.path.join(caminho, f"{nome}-RESULTADO.txt")
        if not os.path.exists(entrada):
            continue
        try:
            ciclos = detectar_impasses(ler_entrada(entrada))
            with open(saida, "w", encoding="utf-8") as arquivo:
                for ciclo in ciclos:
                    arquivo.write(" ".join(ciclo) + "\n")
        except (OSError, ValueError) as erro:
            print(f"{nome}: {erro}")
            continue
        print(saida)


if __name__ == "__main__":
    main()
