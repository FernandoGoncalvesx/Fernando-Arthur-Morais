def ordem(nome):
    return (0 if nome.startswith("P") else 1, int(nome[1:]))


def detectar_impasses(grafo):
    # Cada ciclo é visitado a partir de seu menor vértice, sem rotações repetidas.
    vertices = sorted(grafo, key=ordem)
    posicoes = {vertice: indice for indice, vertice in enumerate(vertices)}
    vizinhos = {v: sorted(grafo[v], key=ordem) for v in vertices}
    inverso = {v: [] for v in vertices}
    for origem in vertices:
        for destino in vizinhos[origem]:
            inverso[destino].append(origem)
    ciclos = set()
    for inicio in vertices:
        limite = posicoes[inicio]
        # Descarta caminhos que não conseguem voltar ao início.
        retornam = {inicio}
        pendentes = [inicio]
        while pendentes:
            atual = pendentes.pop()
            for anterior in inverso[atual]:
                if posicoes[anterior] >= limite and anterior not in retornam:
                    retornam.add(anterior)
                    pendentes.append(anterior)
        caminho = [inicio]
        ativos = {inicio}
        pilha = [iter(vizinhos[inicio])]
        while pilha:
            proximo = next(pilha[-1], None)
            if proximo is None:
                pilha.pop()
                ativos.remove(caminho.pop())
            elif proximo == inicio:
                ciclos.add(tuple(sorted(caminho, key=ordem)))
            elif proximo in retornam and proximo not in ativos:
                ativos.add(proximo)
                caminho.append(proximo)
                pilha.append(iter(vizinhos[proximo]))
    return sorted(ciclos, key=lambda ciclo: tuple(map(ordem, ciclo)))
