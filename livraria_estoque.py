estoque = {}




def adicionar_livro():
    titulo = input("\nTitulo do livro ").strip().lower()
    quantidade = int(input("\nQuantidade para adiciomnar: "))

    if titulo in estoque:
        estoque[titulo] += quantidade

    else:
        estoque[titulo] = quantidade
    print(f"\n{quantidade} unidade(s) de '{titulo}' adicionadas(s).\n")

    
def remover_unidades():
    titulo = input("Livro não encontrado no estoque.").strip


    if titulo not in estoque:
        print("Livro não encontrado no estoque.")
        return
    
    quantidade = int(input("Quantidade a remover"))

    if quantidade > estoque[titulo]:
        print("Não há unidades suficientes para remover.")
        return
    
    estoque[titulo] -= quantidade

    print(f"\n{quantidade} unidade(s) removida(s) de '{titulo}'.")

def consultar_quantidade():
    titulo = input("\nTitulo do livro: ").strip

    if titulo in estoque:
        print(f"\nQuantidade disponivel de {titulo}: {estoque[titulo]}")
    else:
        print("\nLivro não está no estoque.")
    if estoque[titulo] == 0:
        print(f"\nEstoque do livro '{titulo}' zerado.")


def mostrar_estoque():
    if not estoque:
        print("\nEstoque vazio.")
        return
    
    print(f"\nLivros em estoque")
    for titulo in sorted(estoque.keys()):
        print(f"\n{titulo}: {estoque[titulo]}")

def main():
    while True:
        print("\nMENU DE LIVROS\n")
        print("1. Adicionar livro: ")
        print("2. Remover alguma unidade: ")
        print("3. Consultar alguma quantidade: ")
        print("4. Mostrar estoque: ")
        print("5. Sair")
       
        opcao = input("\nEscolha uma opção entre (1-5): ")
        if opcao == "1":
            adicionar_livro()
        elif opcao == "2":
            remover_unidades()
        elif opcao == "3": 
            consultar_quantidade()
        elif opcao == "4":
            mostrar_estoque()
        elif opcao == "5":
            print("\nEncerrando o programa. Até mais!\n")
            break
        else:
            print("\nOpção inválida, tente novamente!\n")



if __name__  == "__main__":
    main()