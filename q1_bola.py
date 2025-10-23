##Crie uma classe Bola cujos atributos são cor e raio. Crie um método que imprime a cor da bola. Crie um método para calcular a área dessa bola. Crie um método para calcular o volume da bola. Crie um objeto dessa classe e calcule a área e o volume, imprimindo ambos em seguida.Obs.: Área da esfera = 4*3.14*r*r Volume da esfera = 4*3.14*r*r*r/3##

class Bola:
    def __init__(self, cor, raio):
        self.cor = cor
        self.raio = raio

    def imprimir_cor(self):
        print(f"A cor da bola é: {self.cor}")

    def calcular_area(self):
        area = 4 * 3.14 * self.raio * self.raio
        return area

    def calcular_volume(self):
        volume = (4 * 3.14 * self.raio * self.raio * self.raio) / 3
        return volume

bola = Bola("vermelha", 5)
bola.imprimir_cor()
area = bola.calcular_area()
volume = bola.calcular_volume()
print(f"A área da bola é: {area}")
print(f"O volume da bola é: {volume}")