class Livro:
    def __init__(self, titulo, autor, ano, isbn): 
        self.titulo = titulo 
        self.autor = autor 
        self.ano = ano 
        self.isbn = isbn 
        self.disponivel = True 
 
class Biblioteca: 
    def __init__(self): 
        self.livros = [] 
        self.emprestimos = {} 
 
    def adicionar_livro(self, livro): 
        """Adiciona um livro à biblioteca""" 
        self.livros.append(livro) 
        return f"Livro '{livro.titulo}' adicionado com sucesso!" 
     
    def buscar_livro(self, termo): 
        """Busca livros por título, autor ou ISBN""" 
        resultados = [] 
        for livro in self.livros: 
            if termo.lower() in livro.titulo.lower() or \
                termo.lower() in livro.autor.lower() or \
                termo == livro.isbn:
                    resultados.append(livro) 
        return resultados 
     
    def emprestar_livro(self, isbn, usuario): 
        """Realiza o empréstimo de um livro""" 
        for livro in self.livros: 
            if livro.isbn == isbn: 
                if livro.disponivel: 
                    livro.disponivel = False 
                    self.emprestimos[isbn] = usuario 
                    return f"Livro '{livro.titulo}' emprestado para {usuario}" 
                else: 
                    return "Livro indisponível para empréstimo" 
        return "Livro não encontrado" 
     
    def devolver_livro(self, isbn): 
        """Realiza a devolução de um livro""" 
        if isbn in self.emprestimos: 
            livro = self._encontrar_livro_por_isbn(isbn) 
            if livro: 
                livro.disponivel = True 
                del self.emprestimos[isbn] 
                return f"Livro '{livro.titulo}' devolvido com sucesso" 
        return "Livro não encontrado ou não estava emprestado" 
      
    def listar_livros_disponiveis(self): 
        """Lista todos os livros disponíveis""" 
        disponiveis = [] 
        for livro in self.livros: 
            if livro.disponivel: 
                disponiveis.append(livro.titulo) 
        return disponiveis 
 
    def _encontrar_livro_por_isbn(self, isbn): 
        """Método auxiliar para encontrar livro por ISBN""" 
        for livro in self.livros: 
            if livro.isbn == isbn:
                return livro 
        return None
     
    def calcular_multa(self, dias_atraso): 
        """ Calcula multa por atraso na devolução (R$ 1,50 por dia) """ 
        if dias_atraso > 0: 
            return dias_atraso * 1.5 
        else: 
            return 0
         
    def processar_devolucao(self, isbn, data_emprestimo, data_devolucao): 
        """ 
        Processa a devolução de um livro e calcula multa se houver atraso. 
        Prazo máximo: 7 dias 
        """ 
        dias_emprestimo = data_devolucao - data_emprestimo 
        resultado_devolucao = self.devolver_livro(isbn) 
        if "sucesso" in resultado_devolucao: 
            if dias_emprestimo > 7: 
                dias_atraso = dias_emprestimo - 7 
                multa = self.calcular_multa(dias_atraso) 
                return f"{resultado_devolucao}. Multa: R$ {multa:.2f}" 
            return resultado_devolucao 
        return resultado_devolucao


