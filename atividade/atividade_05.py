#5. O cardápio de uma lanchonete é o seguinte:
#Especificação Código Preço
#Cachorro Quente 100 R$ 1,20
#Bauru Simples 101 R$ 1,30
#Bauru com ovo 102 R$ 1,50
#Hambúrguer 103 R$ 1,20
#Cheeseburguer 104 R$ 1,30
#Refrigerante 105 R$ 1,00
#Faça um programa que leia o código dos itens pedidos e as quantidades desejadas. Calcule
#e mostre o valor a ser pago por item (preço * quantidade) e o total geral do pedido.
#Considere que o cliente deve informar quando o pedido deve ser encerrado.
# Mensagem de boas-vindas
mensagem = " *** Bem-vindo à X-Impacta Lanches! ***"
print(mensagem)

input("Abra sua Câmera e Scanner no QR Code para abrir o cardápio e pressione ENTER...")

print("""
Especificação         | Código    |  Preço  |
Cachorro Quente       | 100 ----- | R$ 1,20 |
Bauru Simples         | 101 ----- | R$ 1,30 |
Bauru com ovo         | 102 ----- | R$ 1,50 |
Hambúrguer            | 103 ----- | R$ 1,20 |
Cheeseburguer         | 104 ----- | R$ 1,30 |
Refrigerante          | 105 ----- | R$ 1,00 |
""")

precos = {
    100: 1.20,
    101: 1.30,
    102: 1.50,
    103: 1.20,
    104: 1.30,
    105: 1.00
}

total = 0

while True:
    codigo = int(input("\nDigite o código do item (0 para encerrar): "))
    if codigo == 0:
        break
    if codigo not in precos:
        print("Código inválido! Tente novamente.")
        continue
    quantidade = int(input("Digite a quantidade: "))
    item = precos[codigo] * quantidade
    print(f"Valor a pagar pelo item: R$ {item:.2f}")
    total += item

print(f"\nTotal geral do pedido: R$ {total:.2f}")
print("Obrigado por comprar na X-Impacta Lanches! Volte sempre!")


