class Livro:
    def __init__(self, titulo, autor, ano_publicacao, preco, quantidade_estoque):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.preco = preco
        self.quantidade_estoque = quantidade_estoque 

    def exibir_dados(self):
        print(f"titulo: {self.titulo}, autor: {self.autor}, ano de publicação: {self.ano_publicacao}, preço: {self.preco}, quantidade de estoque: {self.quantidade_estoque} ")
            #imrpime todas as informações do livro de forma clara e objetiva
    def vender(self, quantidade_vendas):
         if (quantidade_vendas <= self.quantidade_estoque): #parametro de quantidade(inteiro)
             self.quantidade_estoque -= quantidade_vendas
             print(f"Venda realizada com sucesso! Nova quantidade de estoque: {self.quantidade_estoque} unidades")
         else:
            print("Erro: Estoque insuficiente para realizar a venda.")

    def adicionar_estoque (self, quantidade_vendas):
        self.quantidade_estoque += quantidade_vendas
        print(f"{quantidade_vendas} unidades adicionadas ao estoque")
        print(f"No total em estoque: {self.quantidade_estoque} unidades") 

livro1 = Livro(" Diário de um banana", " Jeff Kinney", 2007, 69.69, 30)
livro1.exibir_dados()

livro2 = Livro(" Diário de uma Garota nada popular" ," Rachel Russel", 2009, 20.99, 35)
livro2.exibir_dados()

livro3 = Livro(" Diário de Anne Frank", " Anne Frank", 1947, 29.99, 40 )
livro3.exibir_dados()