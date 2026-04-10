class Aluno:
    def __init__(self, nome, idade, cpf, endereco, nota1, nota2, nota3):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.endereco = endereco
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3

    def ver_infos(self):
        print("===== Informações do aluno =====")
        print(f"Nome: {self.nome}\nIdade: {self.idade}\nEndereço: {self.endereco}")
    

aluno1 = Aluno("Ryan", 18, 1234567890, "Rua 31", 10, 7, 7)

aluno1.ver_infos()