from domain.pessoa_repository import InterfacePessoa
class RepositorioDB(InterfacePessoa):

    DB_LIST = []

    def save(self, pessoa):
        self.DB_LIST.append(pessoa)
        return self.DB_LIST
    
    def remove(self, pessoa):
        self.DB_LIST.remove(pessoa)