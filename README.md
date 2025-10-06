# T2 - Circuitos Eulerianos

Este projeto implementa algoritmos para verificar a existência e encontrar circuitos eulerianos em grafos não direcionados.

## Ambiente de Execução

- **Linguagem:** Python 3.9+
- **Bibliotecas:** `algs4`, `pytest`

### Configuração do Ambiente

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-seu-repositorio>
    cd T2-CIRCUTIOS-EULERIANOS
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    python -m venv .venv
    # No Linux/macOS:
    source .venv/bin/activate
    # No Windows:
    .\.venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

## Como Executar o Programa

Para analisar um grafo e encontrar o circuito euleriano, execute o `main.py` a partir da raiz do projeto, passando o caminho do arquivo de dados como argumento.

```bash
python src/main.py data/c4.txt
```

Exemplos:

```bash
python src/main.py data/c4.txt
python src/main.py data/desconexo.txt
python src/main.py data/konigsberg.txt
```

## Como Executar os Testes

Certifique-se de estar na raiz do projeto `T2-CIRCUTIOS-EULERIANOS` (onde está o arquivo `pytest.ini`). Alguns comandos úteis:

- Rodar todos os testes:
  ```bash
  pytest
  ```

- Rodar com saída reduzida:
  ```bash
  pytest -q
  ```

- Rodar um arquivo específico:
  ```bash
  pytest tests/test_eulerian_logic.py
  ```

- Rodar filtrando por palavra‑chave:
  ```bash
  pytest -k "eulerian"
  ```

## Análise de Complexidade

*(Esta seção deve ser preenchida pelo aluno ao final do trabalho)*

### Algoritmo de Hierholzer

  - **Complexidade de Tempo:** ...
  - **Complexidade de Espaço:** ...

### Algoritmo de Fleury

  - **Complexidade de Tempo:** ...
  - **Complexidade de Espaço:** ...

<!-- end list -->
