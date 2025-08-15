mensagem = " ***Bem Vindo ao Posto!*** \n---Siga Bem Caminhoneiro---"
print(mensagem)


tipo = input("Tipo de combustível (A-álcool, G-gasolina): ").upper()
litros = float(input("Litros vendidos: "))

if tipo == "A":
    preco = 1.90
    desconto = 0.03 if litros <= 20 else 0.05
elif tipo == "G":
    preco = 2.50
    desconto = 0.04 if litros <= 20 else 0.06
else:
    print("Tipo inválido!")
    exit()

total = litros * preco * (1 - desconto)
print(f"Valor a pagar: R$ {total:.2f}")


