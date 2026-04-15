
#operadores lógicos

#and (e) or (ou) not(não)

#None pode ser usado como "não há dados"

#são considerados falsy
#0 - 0.0 - '' - False (string vazia é tido como false)


#exemplo


#este é o operador or
#basta que uma das condições seja verdadeira

entrada = input("[E]ntrar [S]sair ")
senha_digitada = input("Digite a senha: ")
senha_permitida = "123456"

if (entrada == "E" or entrada == "e") and senha_digitada == senha_permitida:
  print("Entrar")
else:
  print("Sair")
