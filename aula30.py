
"""

CONSTANTES -> "variáveis" fixas, ou seja, não terão auteração de valor
Muitas condições no mesmo if (ruim)
      <- contagem de complexidade (ruim)


"""

#Exemplo

velocidade_carro = 65 #velocidade atual do carro
local_carro = 97 #local onde o carro está

RADAR_1 = 60 # velocidade máxima do radar 1
LOCAL_1 = 100 # local onde o radar 1 está
RADAR_RANGE = 1 # a distância onde o radar pega


#vamos atribuir valores condicionais em variáveis para tornar o código mais legivel

vel_carro_acima_radar_1 = velocidade_carro > RADAR_1

carro_passou_radar_1 = local_carro >= (LOCAL_1 - RADAR_RANGE) and \
                       local_carro <= (LOCAL_1 + RADAR_RANGE)

carro_foi_multado_radar_1 = carro_passou_radar_1 and vel_carro_acima_radar_1

if vel_carro_acima_radar_1:
  print("O carro passou acima da velocidade permitida")
  print(f'Velocidade do carro {velocidade_carro}')
else:
  print("Velocidade permitida")

if carro_passou_radar_1:
  print("Carro passou pelo radar 1")
else:
  print("Carro não passou pelo radar 1")

if carro_foi_multado_radar_1:
  print("O carro foi multado no radar 1")
else:
  print("Carro não recebeu multa no radar 1")
