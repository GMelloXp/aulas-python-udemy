
#vamos utilizar f strings para melhorar a visualização e melhorar o código

nome = "Gabriel Melo"
altura = 1.62
peso = 100
imc = peso/altura**2

#quando utilizamos esse f antes das " " ou '', indicamos que podemos
#utilizar variáveis dentro das aspas, utilizando {variavel}
resultado = f"{nome} tem {altura}m de altura, pesa {peso}Kg e seu imc é: {imc:.2f}"

print(resultado)
