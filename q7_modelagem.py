##Crie  uma  modelagem  de  classes  para  uma  agenda  capaz  de  armazenar contatos. Através dessa agenda é possível incluir, remover, buscar e listar contatos já cadastrados. nao sao necessario muitos atributos

class Contato:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone
class Agenda:
    def __init__(self):
        self.contatos = []
    def incluir_contato(self, contato):
        self.contatos.append(contato)
    def remover_contato(self, nome):
        for contato in self.contatos:
            if contato.nome == nome:
                self.contatos.remove(contato)
                break
    def buscar_contato(self, nome):
        for contato in self.contatos:
            if contato.nome == nome:
                return contato
        return None
    def listar_contatos(self):
        for contato in self.contatos:
            print(f"Nome: {contato.nome}, Telefone: {contato.telefone}")
agenda = Agenda()
agenda.incluir_contato(Contato("João", "1234-5678"))
agenda.incluir_contato(Contato("Maria", "9876-5432"))
agenda.listar_contatos()
agenda.remover_contato("João")
agenda.listar_contatos()
contato = agenda.buscar_contato("Maria")
if contato:
    print(f"Contato encontrado: Nome: {contato.nome}, Telefone: {contato.telefone}")
else:
    print("Contato não encontrado")
    




