
#operadores in e not in
# strings são iteraveis

# nome = "Gabriel"

# print(nome[1])
# print(nome[-6])
# print(10 * "-")

# print("l" in nome)
# print("A" in nome)
# print ("m" not in nome)

nome = input("Digite o seu nome: ")
encontrar = input("O que deseja encontrar? ")

if encontrar in nome:
  print(f'{encontrar} está em {nome}')
else:
  print(f'{encontrar} não está em {nome}')
