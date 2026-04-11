class Aluno:
    def __init__(self, nome, idade, cpf, endereco, nota1, nota2, nota3, nota4):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.endereco = endereco
        self.media = ""
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.nota4 = nota4

    def ver_infos(self):
        print("\n===== Informações do aluno =====\n")
        print(f"Nome: {self.nome}\nIdade: {self.idade} anos\nEndereço: {self.endereco}\n")

    def ver_notas(self):
        print("===== Notas do aluno =====\n")
        print(f"Nota 1: {self.nota1}\nNota 2: {self.nota2}\nNota 3: {self.nota3}\nNota 4: {self.nota4}\n")

    def resultado(self):
        self.media = (self.nota1 + self.nota2 + self.nota3 + self.nota4) / 4

        print("===== Resultado final =====")
        
        if self.media >= 5 and self.media <= 6:
            print(f"\nSua média foi {self.media}, você está aprovado, porém tenha mais atenção no próximo ano!\n")
        elif self.media >= 7:
            print(f"\nParabéns, sua média foi {self.media}, está aprovado!\n")
        else:
            print(f"\nSua média foi {self.media}, você reprovou.\n")