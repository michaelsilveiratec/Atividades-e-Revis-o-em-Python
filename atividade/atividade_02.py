#Faça um programa para um caixa eletrônico. O programa deverá perguntar ao usuário a
#valor do saque e depois informar quantas notas de cada valor serão fornecidas. 

# As notas disponíveis serão as de 1, 5, 10, 50 e 100 reais. O valor mínimo é de 10 reais e o máximo
#de 600 reais. 

# O programa não deve se preocupar com a quantidade de notas existentes na máquina.

#• Exemplo 1: Para sacar a quantia de 256 reais, o programa fornece duas notas de 100,
#uma nota de 50, uma nota de 5 e uma nota de 1;

#• Exemplo 2: Para sacar a quantia de 399 reais, o programa fornece três notas de 100, uma
#nota de 50, quatro notas de 10, uma nota de 5 e quatro notas de 1.

mensagem = "        ***Bem Vindo ao Caixa Eletrônico!*** \n---O valor mínimo no caixa é R$ 10,00 e o máximo R$ 600,00 ---\n          ---Qual o valor que deseja Sacar?---"
print(mensagem)

valor_desejado =int(input('Digite o valor de Saque(De 10 ate 600)'))
print(f'Saque Efetuado com Sucesso R$',valor_desejado)

if 10 <= valor_desejado <= 600:
    print(f'notas de 100: {valor_desejado//100}')
    valor_desejado %=100

    print(f'notas de 50: {valor_desejado//50}')
    valor_desejado %=50

    print(f'notas de 10: {valor_desejado//10}')
    valor_desejado %=10

    print(f'notas de 5: {valor_desejado//5}')
    valor_desejado %=5

    print(f'notas de 1: {valor_desejado//1}')
    
else:
    print("valor inválido")
