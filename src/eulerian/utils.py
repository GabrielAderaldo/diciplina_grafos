# Arquivo para funções auxiliares, como carregar o grafo.
from algs4.graph import Graph

def load_graph_from_file(filepath: str) -> Graph:
    """
    Lê um arquivo no formato algs4 e retorna um objeto Graph.
    """
    txtArr = open(filepath).readlines()
    
    g = Graph(int(txtArr[0]))


    for txtValue in txtArr:
        if txtValue.split().__len__() == 1:
            continue
        (v,w) = txtValue.split()
        g.add_edge(int(v),int(w))

    return g


