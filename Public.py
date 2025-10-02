class Pessoa:
    def __init__(self, nome):
        self.nome = nome #Atrbuto Público

p = Pessoa("Ana")
print(p.nome) #Acessando de fora
p.nome = "Ana Silva" #Modificando de fora
print(p.nome)
    