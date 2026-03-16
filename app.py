from domain.pessoa import Pessoa 
from use_case.criar_pessoa import CriarPessoa, RemoverPessoa
from infrastructure.repository import RepositorioDB

repo = RepositorioDB()
use_case_criar = CriarPessoa(repo)
use_case_remover = RemoverPessoa(repo)

while True:
    print("Deseja Adicionar ou remover uma pessoa ? ")
    print("Para adicionar digite 1 e para remover digite 2")
    escolha = int(input(":"))
    if escolha == 1: 
        choice = str(input("Digite um nome: "))
        choice2 = int(input("Digite uma idade: "))
        pessoa = Pessoa(choice, choice2)
        use_case_criar.execute(pessoa)
    elif escolha == 2:
        choice_r = str(input("Digite um nome: "))
        for indice, pessoa in enumerate(repo.DB_LIST):
            if pessoa.nome == choice_r:
                pessoa_indice = repo.DB_LIST[indice]
                use_case_remover.execute(pessoa_indice)    
            else:
                print("Nome invalido")
    print(repo.DB_LIST)