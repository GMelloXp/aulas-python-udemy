
#operadores lógicos

#and (e) or (ou) not(não)

#None pode ser usado como "não há dados"

#exemplo


#este é o operador and
#todas as condições precisam ser verdadeiras

entrada = input("[E]ntrar [S]sair ")
senha_digitada = input("Digite a senha: ")
senha_permitida = "123456"

if entrada == "E" and senha_digitada == senha_permitida:
  print("Entrar")
else:
  print("Sair")

#são considerados falsy
#0 - 0.0 - '' - False (string vazia é tido como false)
