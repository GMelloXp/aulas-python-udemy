

"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.

"""

#Resolução exercício 1

# numero = input("Digite um número inteiro: ")

# try:
#     numero_inteiro = int(numero)
#     numero_par = "é par"
#     numero_impar = "é ímpar"

#     if numero_inteiro % 2 == 0:
#       print(f'O número {numero_inteiro} {numero_par}. ')
#     else:
#       print(f'O número {numero_inteiro} {numero_impar}. ')
# except:
#   print('Isto não é um número inteiro.')

"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário
descrito, exiba a saudação apropriada. Ex.
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""


#Resolução exercício 2

# informe_hora = input("Informe as horas em números inteiros: ")

# try:

#     hora_informada = int(informe_hora)

#     hora_do_dia = hora_informada >= 0 and hora_informada <= 11
#     saudacao_bom_dia = "Bom dia!"

#     hora_da_tarde = hora_informada >= 12 and hora_informada <= 17
#     saudacao_boa_tarde = "Boa tarde!"

#     hora_da_noite = hora_informada >= 18 and hora_informada <= 23
#     saudacao_boa_noite = "Boa noite!"

#     if hora_do_dia:
#       print(f'{saudacao_bom_dia}')
#     elif hora_da_tarde:
#       print(f'{saudacao_boa_tarde}')
#     elif hora_da_noite:
#       print(f'{saudacao_boa_noite}')
#     else:
#       print('Digite o horário entre 0 e 23')

# except:
#   print("Digite apenas números inteiros.")

"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande".
"""

nome_usuario = input("Digite seu nome: ")


tamanho_nome_usuario = len(nome_usuario)

    #criando constantes
nome_curto = "Seu nome é curto"
nome_normal = "Seu nome é normal"
nome_longo = "Seu nome é muito grande"

if tamanho_nome_usuario <= 4:
  print(nome_curto)
elif tamanho_nome_usuario <= 6:
  print(nome_normal)
else:
  print(nome_longo)
