# Arquivo para a lógica principal de verificação e busca do circuito.
from algs4.graph import Graph,Bag
from typing import List, Optional


def check_even_degrees(graph: Graph) -> bool:
    """
    Verifica se todos os vértices do grafo têm grau par.
    Vértices isolados (grau 0) são considerados como tendo grau par.
    """
    for _,i in enumerate(range(graph.V)):
         if (graph.adj[i].size()%2) != 0:
             return False
    return True

    #return all(graph.adj[i].size(i) % 2 == 0 for i in range(graph.V))

def is_connected_ignoring_isolated(graph: Graph) -> bool:
    """
    Verifica se o grafo é conexo, ignorando vértices de grau 0.
    Se o grafo não tiver arestas, é considerado conexo.
    """
    def run_dfs(actualVertice):
        visited.add(actualVertice)
        for nVertices in graph.adj[actualVertice]:
            if nVertices not in visited:
                run_dfs(nVertices)
    
    

    if not (safeVertices := {i for i in range(graph.V) if graph.adj[i].size() > 0}):
        return True
    firstEntry = next(iter(safeVertices))
    visited = set()
    run_dfs(firstEntry)
    return len(visited) == len(safeVertices)

def find_eulerian_circuit(graph: Graph) -> Optional[List[int]]:
    """
    Encontra um circuito euleriano no grafo usando o algoritmo de Hierholzer.
    Retorna uma lista de vértices representando o circuito, ou None se não for euleriano.
    """
    

    # verificando se o grafico é valido:
    if not is_connected_ignoring_isolated(graph):
        return None
    visited = set()
    def run_dfs(actualVertice):
        visited.add(actualVertice)
        for nVertices in graph.adj[actualVertice]:
            if nVertices not in visited:
                run_dfs(nVertices)
    run_dfs(graph.adj[0].size())
    
    
      
