from domain.pessoa_repository import InterfacePessoa
from domain.pessoa import Pessoa

class CriarPessoa:
    def __init__(self, repositorio: InterfacePessoa ):
        self.repositorio = repositorio

    def execute(self, pessoa: Pessoa):
        self.repositorio.save(pessoa)
        return pessoa

class RemoverPessoa:
    def __init__(self, repositorio: InterfacePessoa):
        self.repositorio = repositorio

    def execute(self, pessoa: Pessoa):
        self.repositorio.remove(pessoa)
        return

        