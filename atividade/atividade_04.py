#4. Desenvolver um programa para verificar a nota dos alunos em uma prova com 10
#questões. O programa deve seguir os seguintes passos:

#• Perguntar ao aluno a resposta de cada uma das 10 questões. ok
#• Comparar as respostas fornecidas pelo aluno com o gabarito da prova. ok
#• Calcular o total de acertos, atribuindo 1 ponto para cada resposta correta. ok
#• Após cada aluno utilizar o sistema, perguntar se outro aluno deseja fazer a prova. ok
#Após todos os alunos terem respondido, o programa deve informar:
#• O maior e o menor número de acertos entre os alunos.
#• O total de alunos que utilizaram o sistema.
#• A média das notas da turma.

questions = [
    {"pergunta": "1. Qual pesquisador desenvolveu o conceito de “cibernética”?",
     "opcoes": ["A) Geoffrey Hinton", "B) Norbert Wiener", "C) Alan Turing", "D) John McCarthy"],
     "resposta": "B"},
    {"pergunta": "2. Qual tecnologia foi considerada o primeiro chatbot da história?",
     "opcoes": ["A) Watson", "B) Siri", "C) Eliza", "D) Alexa"],
     "resposta": "C"},
    {"pergunta": "3. O que foi o \"Logic Theorist\"?",
     "opcoes": ["A) Programa para análise de voz", "B) Sistema de teoremas matemáticos", "C) Tradutor automático", "D) Motor de busca"],
     "resposta": "B"},
    {"pergunta": "4. O “argumento do quarto chinês” foi criado para:",
     "opcoes": ["A) Defender o teste de Turing", "B) Criticar a compreensão real de IA", "C) Criar novas redes neurais", "D) Testar algoritmos de tradução"],
     "resposta": "B"},
    {"pergunta": "5. A expressão “IA forte” refere-se a:",
     "opcoes": ["A) Algoritmos de busca mais rápidos", "B) Máquinas autoconscientes", "C) IA especializada", "D) Big Data"],
     "resposta": "B"},
    {"pergunta": "6. Quem desenvolveu a linguagem Lisp?",
     "opcoes": ["A) John McCarthy", "B) Alan Turing", "C) Seymour Papert", "D) Ray Kurzweil"],
     "resposta": "A"},
    {"pergunta": "7. O programa SAINT foi criado para:",
     "opcoes": ["A) Reconhecimento facial", "B) Resolver cálculos de calouros", "C) Jogar xadrez", "D) Tradução de textos"],
     "resposta": "B"},
    {"pergunta": "8. A “explosão combinatória” citada no relatório Lighthill refere-se a:",
     "opcoes": ["A) Aumento de preços", "B) Complexidade excessiva de modelos", "C) Crescimento de redes sociais", "D) Falta de hardware"],
     "resposta": "B"},
    {"pergunta": "9. Quem previu que máquinas fariam qualquer tarefa humana em 20 anos (1965)?",
     "opcoes": ["A) Herbert Simon", "B) Marvin Minsky", "C) Alan Turing", "D) Norbert Wiener"],
     "resposta": "A"},
    {"pergunta": "10. O Mark 1 Perceptron foi criado por:",
     "opcoes": ["A) Frank Rosenblatt", "B) Geoffrey Hinton", "C) Warren McCulloch", "D) Claude Shannon"],
     "resposta": "A"},
]

def quiz():
    print("=== Simulado 2 – Introdução à Inteligência Artificial ===\n")
    total = len(questions)
    acertos = 0

    for q in questions:
        print(q["pergunta"])
        for opcao in q["opcoes"]:
            print(opcao)
        while True:
            resposta = input("Sua resposta (A, B, C ou D): ").strip().upper()
            if resposta in ['A', 'B', 'C', 'D']:
                break
            else:
                print("Resposta inválida. Digite A, B, C ou D.")
        if resposta == q["resposta"]:
            acertos += 1
        print()

    print(f"Você acertou {acertos} de {total} questões.")
    print(f"Percentual de acerto: {acertos/total*100:.2f}%")
    return acertos


if __name__ == "__main__":
    resultados = []
    while True:
        acertos = quiz()
        resultados.append(acertos)

        continuar = input("Outro aluno deseja fazer a prova? (S/N): ").strip().upper()
        if continuar != "S":
            break


    maior = max(resultados)
    menor = min(resultados)
    total_alunos = len(resultados)
    media_turma = sum(resultados) / total_alunos

    print("\n=== Estatísticas Finais ===")
    print(f"Maior número de acertos: {maior}")
    print(f"Menor número de acertos: {menor}")
    print(f"Total de alunos: {total_alunos}")
    print(f"Média de acertos da turma: {media_turma:.2f}")
