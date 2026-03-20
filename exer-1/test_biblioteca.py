import pytest
from libraryRevised import Livro, Biblioteca

# pytest test_biblioteca.py -v

# ==========================================
# FIXTURE (PREPARAÇÃO DE AMBIENTE)
# ==========================================
# O pytest permite criar "fixtures", que preparam dados para usarmos nos testes sem repetir código.
@pytest.fixture
def biblioteca_pronta():
    bib = Biblioteca()
    l1 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, "1111")
    l2 = Livro("1984", "George Orwell", 1949, "2222")
    bib.adicionar_livro(l1)
    bib.adicionar_livro(l2)
    return bib

# ==========================================
# 1. TESTAR A CLASSE LIVRO
# ==========================================
def test_criacao_livro():
    """Verificar se os atributos são atribuídos corretamente"""
    livro = Livro("Dom Casmurro", "Machado de Assis", 1899, "3333")
    
    assert livro.titulo == "Dom Casmurro"
    assert livro.autor == "Machado de Assis"
    assert livro.ano == 1899
    assert livro.isbn == "3333"
    assert livro.disponivel is True  # O livro deve nascer disponível

# ==========================================
# 2. TESTAR A CLASSE BIBLIOTECA
# ==========================================
def test_adicionar_livro():
    """Testar adicionar_livro() com diferentes tipos de livro"""
    bib = Biblioteca()
    livro1 = Livro("Livro A", "Autor A", 2000, "123")
    livro2 = Livro("Livro B", "Autor B", 2020, "456")
    
    resultado1 = bib.adicionar_livro(livro1)
    resultado2 = bib.adicionar_livro(livro2)
    
    assert resultado1 == "Livro 'Livro A' adicionado com sucesso!"
    assert len(bib.livros) == 2
    assert livro1 in bib.livros
    assert livro2 in bib.livros

def test_buscar_livro(biblioteca_pronta):
    """Testar buscar_livro() com diferentes termos de busca"""
    # Busca por título (parcial e minúsculo)
    busca_titulo = biblioteca_pronta.buscar_livro("anéis")
    assert len(busca_titulo) == 1
    assert busca_titulo[0].titulo == "O Senhor dos Anéis"

    # Busca por autor
    busca_autor = biblioteca_pronta.buscar_livro("Orwell")
    assert len(busca_autor) == 1
    assert busca_autor[0].isbn == "2222"

    # Busca por ISBN exato
    busca_isbn = biblioteca_pronta.buscar_livro("1111")
    assert len(busca_isbn) == 1

def test_emprestar_livro(biblioteca_pronta):
    """Testar emprestar_livro() em diferentes cenários"""
    # 1. Cenário: Sucesso
    resultado_sucesso = biblioteca_pronta.emprestar_livro("1111", "Carlos")
    assert resultado_sucesso == "Livro 'O Senhor dos Anéis' emprestado para Carlos"
    assert biblioteca_pronta.emprestimos["1111"] == "Carlos"
    
    # 2. Cenário: Livro indisponível (tentar pegar o que o Carlos já pegou)
    resultado_indisponivel = biblioteca_pronta.emprestar_livro("1111", "Ana")
    assert resultado_indisponivel == "Livro indisponível para empréstimo"
    
    # 3. Cenário: Livro não encontrado (ISBN inexistente)
    resultado_nao_encontrado = biblioteca_pronta.emprestar_livro("9999", "João")
    assert resultado_nao_encontrado == "Livro não encontrado"

def test_devolver_livro(biblioteca_pronta):
    """Testar devolver_livro() em diferentes cenários"""
    # Preparando o cenário: emprestando um livro primeiro
    biblioteca_pronta.emprestar_livro("2222", "Maria")
    
    # 1. Cenário: Devolução com sucesso
    resultado_sucesso = biblioteca_pronta.devolver_livro("2222")
    assert resultado_sucesso == "Livro '1984' devolvido com sucesso"
    assert "2222" not in biblioteca_pronta.emprestimos
    
    # 2. Cenário: Livro não encontrado ou não estava emprestado
    resultado_falha = biblioteca_pronta.devolver_livro("8888")
    assert resultado_falha == "Livro não encontrado ou não estava emprestado"

def test_listar_livros_disponiveis(biblioteca_pronta):
    """Testar listar_livros_disponiveis()"""
    # Inicialmente, temos 2 livros disponíveis vindos da fixture
    disponiveis_inicio = biblioteca_pronta.listar_livros_disponiveis()
    assert len(disponiveis_inicio) == 2
    assert "1984" in disponiveis_inicio
    
    # Emprestar um livro deve removê-lo da lista de disponíveis
    biblioteca_pronta.emprestar_livro("2222", "Lucas")
    disponiveis_depois = biblioteca_pronta.listar_livros_disponiveis()
    assert len(disponiveis_depois) == 1
    assert "1984" not in disponiveis_depois
    assert "O Senhor dos Anéis" in disponiveis_depois

# ==========================================
# 3. TESTAR A FUNÇÃO CALCULAR_MULTA
# ==========================================
def test_calcular_multa():
    """Testar a função calcular_multa() em 3 cenários"""
    bib = Biblioteca()
    
    # Testar com dias_atraso positivo (ex: 3 dias * 1.5 = 4.5)
    assert bib.calcular_multa(3) == 4.5
    
    # Testar com dias_atraso igual a zero (deve retornar 0)
    assert bib.calcular_multa(0) == 0
    
    # Testar com dias_atraso negativo (devolvido antes do prazo)
    assert bib.calcular_multa(-2) == 0