##9. Com base no exercício anterior, crie um sistema de cadastro e a classe Cliente. Seu programa deve perguntar se o usuário quer cadastrar um novo cliente, alterar um cadastro ou sair. Dica: Você pode fazer esse exercício criando uma classe Sistema, que irá controlar o sistema de cadastros. Essa classe deve ter o atributo cadastro e os métodos para imprimir os cadastrados, cadastrar um novo cliente, alterar um cadastro ou sair.##

class Cliente:
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email

    def imprimir_info(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"E-mail: {self.email}")
        
    def __str__(self):
        return f"Cliente(Nome: {self.nome}, Email: {self.email})"

class Sistema:
    def __init__(self):
        self.cadastro = {}

    def menu(self):
        print("\n--- Menu Principal ---")
        print("[1] Cadastrar Novo Cliente")
        print("[2] Alterar Cadastro Existente")
        print("[3] Visualizar Todos os Cadastros")
        print("[4] Sair do Sistema")
        
        while True:
            escolha = input("Digite a opção desejada: ").strip()
            if escolha in ('1', '2', '3', '4'):
                return escolha
            print("Opção inválida.")

    def cadastrar_cliente(self):
        print("\n--- Novo Cadastro ---")
        nome = input("Nome completo: ")
        
        while True:
            try:
                idade = int(input("Idade: "))
                if idade > 0: break
                print("A idade deve ser um número positivo.")
            except ValueError:
                print("Entrada inválida.")

        while True:
            email = input("E-mail (chave única): ").strip().lower()
            if email in self.cadastro:
                print("ERRO: Este e-mail já está cadastrado.")
            else:
                break

        novo_cliente = Cliente(nome, idade, email)
        self.cadastro[email] = novo_cliente
        print(f"\nCliente '{nome}' cadastrado.")

    def alterar_cadastro(self):
        print("\n--- Alterar Cadastro ---")
        email_busca = input("E-mail do cliente para alterar: ").strip().lower()

        if email_busca not in self.cadastro:
            print("ERRO: E-mail não encontrado.")
            return

        cliente_alvo = self.cadastro[email_busca]
        print(f"\nCliente atual: {cliente_alvo.nome}, {cliente_alvo.idade} anos.")

        novo_nome = input("Novo nome (Enter para manter): ").strip()
        if novo_nome:
            cliente_alvo.nome = novo_nome
            
        while True:
            nova_idade_str = input(f"Nova idade (Enter para manter): ").strip()
            if not nova_idade_str: break
            try:
                nova_idade = int(nova_idade_str)
                if nova_idade > 0:
                    cliente_alvo.idade = nova_idade
                    break
                print("A idade deve ser um número positivo.")
            except ValueError:
                print("Entrada inválida.")

        print("\nCadastro alterado. Novas informações:")
        cliente_alvo.imprimir_info()

    def visualizar_cadastros(self):
        print("\n--- Visualização de Cadastros ---")
        
