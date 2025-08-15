#7. Faça um programa que leia um número indeterminado de valores numéricos, encerrando
#a entrada de dados quando for informado um valor igual a −1 (que não deve ser
#armazenado). Após esta entrada de dados, faça:
#• Mostre a quantidade de valores que foram lidos;
#• Exiba todos os valores na ordem em que foram informados, um ao lado do outro;
#• Exiba todos os valores na ordem inversa à que foram informados, um ao lado do outro;
#• Calcule e mostre a soma dos valores;
#• Calcule e mostre a média dos valores;
#• Calcule e mostre a quantidade de valores acima da média calculada;

valores = []

while True:
    try:
        num = float(input("Digite um número (-1 para encerrar): "))
    except ValueError:
        print("Entrada inválida! Digite um número.")
        continue
    
    if num == -1:
        break
    valores.append(num)

if not valores:
    print("Nenhum valor foi informado.")
else:
    
    print(f"\nQuantidade de valores lidos: {len(valores)}")

    print("Valores na ordem informada:", " ".join(map(str, valores)))

    print("Valores na ordem inversa:", " ".join(map(str, valores[::-1])))

    soma = sum(valores)
    print(f"Soma dos valores: {soma}")

    media = soma / len(valores)
    print(f"Média dos valores: {media}")

    acima_media = sum(1 for v in valores if v > media)
    print(f"Quantidade de valores acima da média: {acima_media}")