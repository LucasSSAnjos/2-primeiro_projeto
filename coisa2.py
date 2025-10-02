class Caneta:
    def __init__(self, marca, cor):
        self.marca = marca
        self.cor = cor

    def escrever(self):
        print("Sua caneta eh", self.marca , self.cor)

bic = Caneta("Bic", "Azul")
bic.escrever()

faber = Caneta("FaberCastel", "Preta" )
faber.escrever()


class Bicicleta:
    def __init__(self, modelo, cor, aro):
        self.modelo = modelo
        self.cor = cor
        self.aro = aro

    def pedalar(self):
        print("Sua bicicleta é", self.modelo, self.cor, self.aro)
bmx = Bicicleta("BMX", "Cinza", "aro 15")
bmx.pedalar()

mcmiller = Bicicleta("McMiller", "Branca", "aro 10")
mcmiller.pedalar()

esportiva = Bicicleta("Esportiva", "Rosa", "aro 2")
esportiva.pedalar()