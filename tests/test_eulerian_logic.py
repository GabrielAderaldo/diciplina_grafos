import pytest
from algs4.graph import Graph

# As funções a seguir serão importadas dos módulos que você irá criar
from eulerian.utils import load_graph_from_file
from eulerian.graph_logic import check_even_degrees, is_connected_ignoring_isolated, find_eulerian_circuit

# --- Suíte de Testes para o Carregamento do Grafo ---

def test_load_graph_c4():
    """Verifica se o grafo c4.txt é carregado corretamente."""
    g = load_graph_from_file('data/c4.txt')
    assert g.V == 4
    assert g.E == 4

def test_load_graph_with_isolated_vertices():
    """Verifica o carregamento de um grafo com vértices isolados."""
    g = load_graph_from_file('data/c4_isolado9.txt')
    assert g.V == 10
    assert g.E == 4

def test_load_non_existent_file():
    """Verifica se um erro é lançado ao tentar carregar um arquivo inexistente."""
    with pytest.raises(FileNotFoundError):
        load_graph_from_file('data/arquivo_nao_existe.txt')

# --- Suíte de Testes para as Precondições Eulerianas ---

@pytest.fixture
def graph_c4():
    return load_graph_from_file('data/c4.txt')

@pytest.fixture
def graph_c4_isolated():
    return load_graph_from_file('data/c4_isolado9.txt')

@pytest.fixture
def graph_konigsberg():
    return load_graph_from_file('data/konigsberg.txt')

@pytest.fixture
def graph_desconexo():
    return load_graph_from_file('data/desconexo.txt')

@pytest.fixture
def graph_caminho_triangulo():
    return load_graph_from_file('data/caminho_triangulo.txt')

# Testes para a verificação de graus pares
def test_degrees_are_even_for_c4(graph_c4):
    """c4.txt: Todos os vértices têm grau 2 (par)."""
    assert check_even_degrees(graph_c4) == True

def test_degrees_are_even_for_c4_isolated(graph_c4_isolated):
    """c4_isolado9.txt: Vértices com arestas têm grau par."""
    assert check_even_degrees(graph_c4_isolated) == True

def test_degrees_are_odd_for_konigsberg(graph_konigsberg):
    """konigsberg.txt: Todos os vértices têm grau 3 (ímpar)."""
    assert check_even_degrees(graph_konigsberg) == False

def test_degrees_are_odd_for_caminho_triangulo(graph_caminho_triangulo):
    """caminho_triangulo.txt: Vértices 2 e 5 têm grau ímpar."""
    assert check_even_degrees(graph_caminho_triangulo) == False

# Testes para a verificação de conectividade
def test_is_connected_for_c4(graph_c4):
    """c4.txt: É um ciclo simples, portanto, conexo."""
    assert is_connected_ignoring_isolated(graph_c4) == True

def test_is_connected_for_c4_isolated(graph_c4_isolated):
    """c4_isolado9.txt: O componente com arestas é conexo."""
    assert is_connected_ignoring_isolated(graph_c4_isolated) == True

def test_is_not_connected_for_desconexo(graph_desconexo):
    """desconexo.txt: Possui dois componentes separados."""
    assert is_connected_ignoring_isolated(graph_desconexo) == False

def test_is_connected_for_konigsberg(graph_konigsberg):
    """konigsberg.txt: É um grafo completo (K4), portanto, conexo."""
    assert is_connected_ignoring_isolated(graph_konigsberg) == True

# --- Suíte de Testes para o Algoritmo de Busca do Circuito ---

def is_valid_circuit(graph: Graph, circuit: list):
    """Função helper para validar um circuito euleriano."""
    if not circuit or circuit[0] != circuit[-1]:
        return False
    
    if len(circuit) - 1 != graph.E:
        return False

    edges_in_graph = set()
    for v in range(graph.V):
        for w in graph.adj[v]:
            if v < w:
                edges_in_graph.add((v, w))

    edges_in_circuit = set()
    for i in range(len(circuit) - 1):
        v, w = circuit[i], circuit[i+1]
        if v < w:
            edges_in_circuit.add((v, w))
        else:
            edges_in_circuit.add((w, v))
            
    return edges_in_graph == edges_in_circuit

def test_find_circuit_on_c4(graph_c4):
    """Deve encontrar um circuito euleriano válido para c4.txt."""
    circuit = find_eulerian_circuit(graph_c4)
    assert is_valid_circuit(graph_c4, circuit)

def test_find_circuit_on_c4_isolated(graph_c4_isolated):
    """Deve encontrar um circuito válido ignorando o vértice isolado."""
    circuit = find_eulerian_circuit(graph_c4_isolated)
    assert is_valid_circuit(graph_c4_isolated, circuit)

def test_find_circuit_returns_none_for_non_eulerian(graph_konigsberg, graph_desconexo):
    """Deve retornar None (ou lista vazia) para grafos não-eulerianos."""
    assert find_eulerian_circuit(graph_konigsberg) is None
    assert find_eulerian_circuit(graph_desconexo) is None
