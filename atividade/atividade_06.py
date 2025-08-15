#6. Um funcionário de uma empresa recebe aumento salarial anualmente: Sabe-se que:
#• Esse funcionário foi contratado em 1995, com salário inicial de R$ 1.000,00;
#• Em 1996 recebeu aumento de 1,5% sobre seu salário inicial;
#• A partir de 1997 (inclusive), os aumentos salariais sempre correspondem ao dobro do
#percentual do ano anterior.
#Faça um programa que determine o salário atual desse funcionário. Após concluir isto, altere
#o programa permitindo que o usuário digite o salário inicial do funcionário.

print(" *** Bem-vindo à Contabilidade Impacta *** ")

salario = float(input("Digite o salário inicial R$ "))
ano_contratacao = int(input("Digite o ano de sua contratação: "))

percentual = 1.5 /100  
ano_atual = 2025  

for ano in range(ano_contratacao + 1, ano_atual + 1):
    salario += salario * percentual
    if ano >= 1997:  
        percentual *= 2  

print(f"Salário atual em {ano_atual}: R$ {salario:.1f}")

