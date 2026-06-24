class Conta:
    # método construtor
    def __init__(self, titular, agencia, cpf):
        self.__marca = marca
        self.__modelo = modelo
        self.__placa = f"{random.randint(1000, 9999)}-{random.randint(1,9)}"
        self.__Quilometragem = 0
        self.disponivel = True
        self.__saldo = 0
    
    #encapsulamento (getters e setters)
    @property
    def titular(self):
        return self.__titular
    @titular.setter
    def titular(self, novo_nome):
        self.__titular = novo_nome
    @property
    def marca(self):
        return self.__marca
    @property
    def modelo(self):
        return self.__modelo
    @property
    def placa(self):
        return self.__placa
    @property
    def Quilometragem(self):
        return self.__Quilometragem
    @property
    def disponivel(self):
        return self.__disponivel
        @property
    def saldo(self):
        return self.__saldo
    
    # métodos da classe
    def extrato(self):
        print(f"O modelo e a marca do carro e {self.__modelo} é a {self.__marca}")

    def alugar(self, valor):
        if valor > 0:
            self.__saldo = self.__saldo + valor
            print("tranferencia de alugar deu certo")
        else:
            print("tranferencia de alugar não deu certo")

             def alugar(self, valor):
        if valor > 0:
            self.__saldo = self.__saldo + valor
            print("Depósito efetuado com sucesso!")
        else:
            print("Não foi possível depositar!")

    def saque(self, valor):
        if valor <= self.__saldo and valor > 0:
            self.__saldo = self.__saldo - valor
            print("carro em bom estado pode devolver")
        else:
            print("carro não está em bom estado não pode devolver")

    def transferir(self, valor, conta_destino):
        self.saque(valor)
        conta_destino.deposito(valor)