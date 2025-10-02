class Carro:
    def __init__(self, modelo, ano, cor):
        self.modelo = modelo
        self.ano = ano
        self.velocidade = 0
        self.cor = cor
    def acelerar(self):
        print("acelerar o modelo:",self.modelo, self.cor, self.ano)
        
    def frear(self):
        print("Frear")
        
    def acenderfarol(self):
       print("hh")

gol = Carro("gol",  "verde", 1992)
gol.acelerar()                

fusca = Carro("fusca",   "Azul", 2010)
fusca.acelerar()

celta = Carro("celta",  "Negro", 2011)
celta.acelerar()

camaro = Carro("Camaro",  "Amarelo", 2015)
camaro.acelerar()