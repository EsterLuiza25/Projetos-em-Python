
palestra_ia = set()
    
workshop_python = set()
    
def adicionar_aluno():
    nome = input("\nDigite o nome do aluno: ").strip().lower()
    evento = input("\nDigite qual evento teve participação (IA ou Python): ").strip().lower()
    
    if evento == "ia":
        palestra_ia.add(nome)
        print(f"\n{nome} adicionado à palestra de IA. ")
    elif evento == "python":
        workshop_python.add(nome)
        print(f"\n{nome} adicionado ao workshop de Python.")
    else:
        print("\nEvento inválido. Digite apenas 'IA' ou 'Python.")

def mostrar_ambos():
    ambos = palestra_ia.intersection(workshop_python)
    print("\nAlunos que participaram de ambos os eventos: ")

    if ambos:
        for aluno in ambos:
            print(aluno)
    else: 
        print("\nNenhum aluno participou de ambos os eventos.")

def mostrar_so_ia():
    somente_ia = palestra_ia.difference(workshop_python)
    print("\\nAlunos que participaram somente da palestra de IA: ")

    if somente_ia:
        for aluno in somente_ia:
            print(aluno)
    else: 
        print("\nNenhum aluno participou somente da palestra de IA.")

def mostrar_pelo_menos_um():
    pelomenos_um = palestra_ia.union(workshop_python)
    print("\\nAlunos que participaram de pelo menos um evento: ")

    if pelomenos_um:
        for aluno in pelomenos_um:
            print(aluno)
    else: 
        print("\nNenhum aluno participou de eventos.")

def verificar_participação():
    nome = input("\nDigite o nome do aluno que deseja verificar: ").strip()

    em_ia = nome in palestra_ia
    em_python = nome in workshop_python

    if em_ia and em_python:
        print(f"\n{nome} participou de ambos os eventos.")
    elif em_ia:
        print("\nParticipou somente da palestra de IA.")
    elif em_python:
        print("\nParticipou somente do workshop em python.")
    else:
        print(f"\n{nome}Não participou de nenhum evento.")


def main():
    while True:
        print("\nMENU DE NOTAS\n")
        print("1. Adicionar aluno a um evento: ")
        print("2. Mostrar alunos que participaram de ambos: ")
        print("3. Mostrar alunos que vão participar somente de IA: ")
        print("4. Mostrar alunos que participaram de somente um evento: ")
        print("5. Verificar participação do aluno")
        print("6. Sair")

        opcao = input("\nEscolha uma opção entre (1-6): ")
        if opcao == "1":
            adicionar_aluno()
        elif opcao == "2":
            mostrar_ambos()
        elif opcao == "3": 
            mostrar_so_ia()
        elif opcao == "4":
            mostrar_pelo_menos_um()
        elif opcao == "5":
            verificar_participação()
        elif opcao == "6":
            print("\nEncerrando o programa. Até mais!\n")
            break
        else:
            print("\nOpção inválida, tente novamente!\n")





if __name__ == "__main__":
    main()
