class carro:
    # metodo contrutor
    def _init_(self, id, marca, valor):
        self.id = marca
        self.marca = marca
        self._valor = valor
        self.disponivel = True

    def exibir_detalhes(self):
        print(f"carro {self.id} - {self.marca} - {self.disponivel}")

    def resServar (self):
        if(self.disponivel == True):
            self.disponivel = False
            print("carro reservado com sucesso!")
        else:
            print("o carro está ocupado!")

    def liberar(self):
        if(self.disponivel1 == False):
            self.disponivel1 = True
            print("carro reservado com sucesso!")
        else:
            print("o carro está ocupado!")
            
    def alterar_preco(self, novo_valor):
        self._valor = novo_valor
