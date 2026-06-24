#você foi contratado para desenvolver o sistema de uma empresa de locação de
#veículos. O sistema deve gerenciar os carros que serão alugados. Para isso, use o
#conceito de orientação a objetos, criando uma classe para realizar o controle dos dados.
#cada carro possui: Marca; Modelo; Placa; Valor da diária; Quilometragem atual, onde todo veículo cadastrado deve iniciar com quilometragem = 0;  Disponibilidade (se o carro está disponível para alugar ou não), onde todo veículo cadastrado deve iniciar com disponível = true. O sistema deve possuir as seguintes funcionalidades:
# Exibir as informações do veículo de maneira organizada;
# Realizar o aluguel do carro, somente se o carro estiver disponível;
# Realizar a devolução do carro, somente se o carro estiver alugado, sendo que na devolução a quilometragem deve ser atualizada com um valor maior que a quilometragem armazenada atualmente.
# CÓDIGO PARA TESTE
from carro import Carro
carro = Carro("VW", "Gol", "AAA-0000", 250)
carro.exibir()
carro.alugar()
carro.exibir()
carro.alugar()
carro.devolver(-200)
carro.devolver(200)
carro.devolver(500)
carro.exibir()