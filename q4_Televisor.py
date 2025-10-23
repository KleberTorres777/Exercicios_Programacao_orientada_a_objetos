#Crie uma classe Televisor cujos atributos são: a. fabricante; b. modelo; c. canal atual; d. lista de canais; e e. volume. Faça  métodos  para  aumentar/diminuir  volume,  trocar  o  canal  e sintonizar um novo canal, que adiciona um novo canal à lista de canais (somente se esse canal não estiver nessa lista). No atributo lista de canais, devem estar armazenados todos os canais já sintonizados dessa TV. Obs.: O volume não pode ser menor que zero e maior que cem; só se pode trocar para um canal que já esteja na lista de canais. ##
 
class Televisor:
    def __init__(self, fabricante, modelo):
        self.fabricante = fabricante
        self.modelo = modelo
        self.canal_atual = None
        self.lista_de_canais = []
        self.volume = 50
    def aumentar_volume(self):
        if self.volume < 100:
            self.volume += 1
    def diminuir_volume(self):
        if self.volume > 0:
            self.volume -= 1
    def trocar_canal(self, canal):
        if canal in self.lista_de_canais:
            self.canal_atual = canal
    def sintonizar_canal(self, canal):
        if canal not in self.lista_de_canais:
            self.lista_de_canais.append(canal)
televisor = Televisor("Samsung", "Model X")
televisor.sintonizar_canal(5)
televisor.sintonizar_canal(10)
televisor.trocar_canal(5)
print(f"Canal atual: {televisor.canal_atual}")
televisor.aumentar_volume()
print(f"Volume: {televisor.volume}")
televisor.diminuir_volume()
print(f"Volume: {televisor.volume}")
televisor.trocar_canal(15) 
print(f"Canal atual após tentativa de troca: {televisor.canal_atual}")
televisor.sintonizar_canal(15)
televisor.trocar_canal(15)
print(f"Canal atual após sintonizar e trocar: {televisor.canal_atual}")
print(f"Lista de canais: {televisor.lista_de_canais}")





