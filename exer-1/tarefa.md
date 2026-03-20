# Parte 1: Análise e Identificação de Erros

Identifique pelo menos 5 problemas no código fornecido. Para cada problema, indique:
- Linha(s) onde ocorre
- Tipo de erro (sintático, semântico, de execução)
- Descrição do problema
- Sugestão de correção

---

## Erros Identificados

### Erro 1

| Campo | Detalhe |
|---|---|
| **Linha** | 35 |
| **Tipo** | Execução — `NameError` |
| **Trecho** | `self.emprestimos[isbn] = usuário` |

**Descrição:** O parâmetro da função é `usuario`, mas no código foi usado `usuário` (com acento). Python trata os dois como nomes distintos, causando um `NameError` em tempo de execução.

**Correção:**
```python
self.emprestimos[isbn] = usuario
```

---

### Erro 2

| Campo | Detalhe |
|---|---|
| **Linha** | 62 |
| **Tipo** | Sintático — `SyntaxError` |
| **Trecho** | `if livro.isbn == isbn` |

**Descrição:** A instrução `if` está sem os dois-pontos (`:`) obrigatórios ao final.

**Correção:**
```python
if livro.isbn == isbn:
```

---

### Erro 3

| Campo | Detalhe |
|---|---|
| **Linha** | 66 |
| **Tipo** | Semântico / Execução — `TypeError` |
| **Trecho** | `def calcular_multa(dias_atraso):` |

**Descrição:** `calcular_multa` é um método de instância dentro de uma classe. O primeiro parâmetro de todo método de instância em Python deve ser obrigatoriamente `self`.

**Correção:**
```python
def calcular_multa(self, dias_atraso):
```

---

### Erro 4

| Campo | Detalhe |
|---|---|
| **Linha** | 84 |
| **Tipo** | Execução — `NameError` |
| **Trecho** | `multa = calcular_multa(dias_atraso)` |

**Descrição:** Em Python, para chamar um método da própria classe, é necessário prefixá-lo com `self.`. Sem isso, o interpretador procura uma função global com esse nome e, não encontrando, lança um `NameError`.

**Correção:**
```python
multa = self.calcular_multa(dias_atraso)
```

---

### Erro 5

| Campo | Detalhe |
|---|---|
| **Linhas** | 73 e 80 |
| **Tipo** | Design / Orientação a Objetos |
| **Trecho** | `def processar_devolucao(biblioteca, isbn, data_emprestimo, data_devolucao):` |

**Descrição:** O método está dentro da classe `Biblioteca`, portanto deve usar `self` como primeiro parâmetro — não `biblioteca`. Usar outro nome foge do padrão do Python e torna o código confuso, pois o método parece uma função comum em vez de pertencer à classe.

**Correção:**
```python
def processar_devolucao(self, isbn, data_emprestimo, data_devolucao):
    resultado_devolucao = self.devolver_livro(isbn)
```

---

## Observação Adicional

| Campo | Detalhe |
|---|---|
| **Linha** | 68 |
| **Tipo** | Lógica |
| **Método** | `calcular_multa` |

**Descrição:** Se `dias_atraso` for exatamente `0`, nenhuma condição é satisfeita e a função retorna `None` implicitamente. Isso quebra a formatação `R$ {multa:.2f}` utilizada mais abaixo, pois `None` não é um número.

**Correção:**
```python
        if dias_atraso > 0: 
            return dias_atraso * 1.5 
        else: 
            return 0
```
# Parte 2: Criação de Testes Unitários

Crie um arquivo `test_biblioteca.py` com testes usando **pytest** cobrindo os itens abaixo.

---

## 1. Classe `Livro`

| # | Teste |
|---|---|
| 1.1 | Verificar se todos os atributos são atribuídos corretamente na criação do objeto |

---

## 2. Classe `Biblioteca`

### 2.1 `adicionar_livro()`

| # | Cenário |
|---|---|
| 2.1.1 | Adicionar um livro comum |
| 2.1.2 | Adicionar diferentes tipos de livro |

---

### 2.2 `buscar_livro()`

| # | Cenário |
|---|---|
| 2.2.1 | Busca por termo existente |
| 2.2.2 | Busca por termo inexistente |
| 2.2.3 | Busca com diferentes termos (título, autor, ISBN) |

---

### 2.3 `emprestar_livro()`

| # | Cenário |
|---|---|
| 2.3.1 | Empréstimo realizado com sucesso |
| 2.3.2 | Tentativa com livro indisponível (já emprestado) |
| 2.3.3 | Tentativa com livro não encontrado |

---

### 2.4 `devolver_livro()`

| # | Cenário |
|---|---|
| 2.4.1 | Devolução realizada com sucesso |
| 2.4.2 | Tentativa de devolver livro que não foi emprestado |
| 2.4.3 | Tentativa com ISBN inválido / inexistente |

---

### 2.5 `listar_livros_disponiveis()`

| # | Cenário |
|---|---|
| 2.5.1 | Listar quando há livros disponíveis |
| 2.5.2 | Listar quando todos os livros estão emprestados |
| 2.5.3 | Listar com biblioteca vazia |

---

## 3. Função `calcular_multa()`

| # | Cenário | Comportamento Esperado |
|---|---|---|
| 3.1 | `dias_atraso` positivo | Retorna valor de multa maior que zero |
| 3.2 | `dias_atraso` negativo | Trata o caso sem erro |
| 3.3 | `dias_atraso == 0` | Deve retornar `0` |