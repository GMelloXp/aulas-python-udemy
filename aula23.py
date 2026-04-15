
#operador not
#Usado para inverter expressões
# not True = False
# not False = True

senha = input("Digite a senha: ")

senha_permitida = '123456'

if not senha:
  print("Você não digitou a senha!")
elif senha == senha_permitida:
  print("Você entrou no sistema")
else:
  print("Senha incorreta!")
