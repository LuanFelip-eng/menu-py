# lista_de_prudutos = []
# produtos1= input("me diga o nome de 1 produtos: ")
# produtos2= input("me diga o nome de mais 1 produto: ")
# lista_de_prudutos.append(produtos1)
# lista_de_prudutos.append(produtos2)
# print(lista_de_prudutos)

# numero_de_voltas= 0
# while numero_de_voltas <3:
#     nomes = input("digite um nome: ")
#     print(nomes)
#     numero_de_voltas += 1

# Eu quero um menu com as seguintes opões

# 1 -  cadastrar nome,
# 2 - cadastrar produto
# 3 - listar nomes
# 4 - listar produtos
# 5 - sair
lista_de_nomes=[]
lista_de_produtos=[]
opcao_sair = False
while opcao_sair != True:

    
    menu = int(input('''
    escolha uma opção:
    1 -  cadastrar nome,
    2 - cadastrar produto
    3 - listar nomes
    4 - listar produtos
    5 - sair 
    '''))
    if menu == 1:
        nome = input("me diga o nome: ")
        lista_de_nomes.append(nome)

    elif menu == 2:
        print("parabens você cadastrou um produto")
        produto =input("nome do produto: ")
        lista_de_produtos.append(produto)
    elif menu == 3:
        print("parabens você listou nomes")
        contador = 0
        for nome in lista_de_nomes:
            contador += 1
            print(f"{contador} | {nome.upper()}")
    elif menu == 4:
        print("parabens você listou produtos")
        contador = 0
        for produto in lista_de_produtos:
            contador += 1
            print(f"{contador} | {produto}")
    elif menu == 5:
        print("até mais")
        opcao_sair = True
    else:
        print("não existe essa opção")