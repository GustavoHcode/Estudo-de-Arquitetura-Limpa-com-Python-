from abc import ABC, abstractmethod

class InterfacePessoa(ABC):

    @abstractmethod
    def save(self, pessoa):
        pass

    @abstractmethod
    def remove(self, pessoa):
        pass 