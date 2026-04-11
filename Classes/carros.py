import time

class Carro:
    def __init__(self, marca, modelo, cor):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.porta_aberta = False
        self.cinto_colocado = False

    def ligar_carro(self):
        if self.cinto_colocado == False:
            time.sleep(1)
            print("Você precisa colocar o cinto primeiro para ligar o carro!")
            return

        time.sleep(2)
        print("Ligando carro...")
        time.sleep(2)
        print("Ligando carro...")
        time.sleep(2)
        print("Carro ligado!")

    def abrir_porta(self):
        if self.cinto_colocado == True:
            time.sleep(1)
            print("Primeiro tire o cinto para sair do carro!")
            return

        self.porta_aberta = True
        time.sleep(1)
        print("Você abriu a porta.\n")

    def fechar_porta(self):

        self.porta_aberta = False
        time.sleep(1)
        print("Você fechou a porta.\n")

    def colocar_cinto(self):
        if self.porta_aberta == True:
            time.sleep(1)
            print("Feche a porta para pôr o cinto!")
            return

        self.cinto_colocado = True
        time.sleep(1)
        print("Você colocou seu cinto de segurança.")

    def tirar_cinto(self):
        time.sleep(1)
        print("Você tirou o cinto de segurança!")

meu_carro = Carro("Honda", "Civic", "Preto")

print(f"\nMarca do carro: {meu_carro.marca}\nModelo do carro: {meu_carro.modelo}\nCor do carro: {meu_carro.cor}\n")

meu_carro.abrir_porta()
meu_carro.fechar_porta()
meu_carro.colocar_cinto()
meu_carro.abrir_porta()