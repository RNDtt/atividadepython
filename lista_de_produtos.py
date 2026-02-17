lista = {
    'celular': {'preco': 50, 'qntd': 5},
    'microondas':{'preco': 500, 'qntd': 3},
    '1': {'preco': 100, 'qntd': 5},
}


def main():


    while True:
        menu()
        rsp = input("Escolha uma opção (1-4):  ")

        if rsp == '1':
            print("<<Adição de itens>>")
            adicao_item()
        elif rsp == '2':
            print('<<Remoção de itens>>')
            remover_item()
        elif rsp == '3':
            print("<<Listar itens>>")
            mostrar_lista()
        elif rsp == '4':
            print("<<Atualizar itens>>")
            atualizar_item()
        elif rsp == '5':
            print("<<Obrigado por utilizar nossos serviços>>")
            break

def menu():
    print("Lista Adicionar, remover e lista produtos")
    print("1. Adicionar item")
    print("2. Remover item")
    print("3. Mostrar lista")
    print("4. Atualizar itens")
    print("5. Sair")




def adicao_item():
    while True:
        item=input('Informe o item a ser adicionado:  ')
        preco = input('Informe o preço do item a ser adicionado:  ')
        qntd = input('Informe a quantidade de itens à serem adicionados:  ')
        lista[item] = {'preco':preco, 'qntd':qntd}
        print('Item adicionado com sucesso!')
        rsp = input('Deseja adcionar mais algum item?y/n:  ')
        if rsp == 'n':
            return main()


def remover_item():
    val = input("Deseja remover algum item?y/n:  ")
    if val == 'y':
        item = input('Informe o item a ser removido:  ')
        lista.pop(item)
        print('Item removido com sucesso!')
    else:
        return main()


def mostrar_lista():
    for i in lista:
        print(i)
    while True:
        rsp_1 = input('Deseja mostrar algum item especifico?y/n:  ')
        if rsp_1 == 'y':
            al = input('Sobre qual item deseja saber mais sobre:  ')
            print(lista[al])
        else:
            print("Ok, retornando-o para o menu>>")
            return main()

def atualizar_item():
    while True:
        rsp = input('Deseja atualizar algum item?y/n:  ')
        if rsp == 'y':
            item = input('Informe o item a ser atualizado:  ')
            opcao = input('Informe se deseja alterar | 1. Preço ou 2. Quantidade:  ')
            if opcao == '1':
                preco_new = input('Diga qual o novo valor:  ')
                lista[item].update({'preco':preco_new})
            elif opcao == '2':
                qntd_new = input('Diga a nova quantidade:  ')
                lista[item].update({'qntd':qntd_new})
            else:
                print('ERRO, Valor invalido redirecionando para menu inicial>> ')
                return main()
        else:
            return main()

main()