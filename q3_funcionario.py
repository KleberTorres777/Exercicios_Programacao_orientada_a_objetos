 ##Crie uma classe Funcionario cujos atributos são nome e e-mail. Guarde as  horas  trabalhadas  em  um  dicionário  cujas  chaves  são  o  mês  em  questão e, em outro dicionário, guarde o salário por hora relativo ao mês em questão. Crie um método que retorna o salário mensal do funcionário.##

class Funcionario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self.horas_trabalhadas = {}
        self.salario_por_hora = {}
        self.salario_mensal = 0
    def adicionar_horas_trabalhadas(self, mes, horas):
        self.horas_trabalhadas[mes] = horas
    def adicionar_salario_por_hora(self, mes, salario):
        self.salario_por_hora[mes] = salario
    def calcular_salario_mensal(self, mes):
        if mes in self.horas_trabalhadas and mes in self.salario_por_hora:
            horas = self.horas_trabalhadas[mes]
            salario_hora = self.salario_por_hora[mes]
            self.salario_mensal = horas * salario_hora
            return self.salario_mensal
        else:
            return 0
        
funcionario = Funcionario("João Silva","j@gmail.com")
funcionario.adicionar_horas_trabalhadas("Janeiro", 160)
funcionario.adicionar_salario_por_hora("Janeiro", 25)
salario_janeiro = funcionario.calcular_salario_mensal("Janeiro")
print(f"O salário mensal de {funcionario.nome} em Janeiro é: R$ {salario_janeiro}")

