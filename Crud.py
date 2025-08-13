contatos = []

def adicionar_contato():
    nome = input("Digite o nome do contato: ")
    email = input("Digite o email do contato: ")
    telefone = input("Digite o telefone do contato: ")

    contato = {
        "nome": nome,
        "email": email,
        "telefone": telefone
    }

    contatos.append(contato)
    print(f"Contato '{nome}' adicionado com sucesso.\n")


def listar_contatos():
    if not contatos:
        print("Nenhum contato encontrado.\n")
        return

    for i, contato in enumerate(contatos):
        print(f"{i} - Nome: {contato['nome']}")
        print(f"    Email: {contato['email']}")
        print(f"    Telefone: {contato['telefone']}")
    print()


def atualizar_contato():
    listar_contatos()
    if not contatos:
        return

    try:
        indice = int(input("Digite o indice do contato que deseja atualizar: "))
        if 0 <= indice < len(contatos):
            print("\nDeixe o campo vazio para nao alterar.")
            nome = input(f"Novo nome ({contatos[indice]['nome']}): ")
            email = input(f"Novo email ({contatos[indice]['email']}): ")
            telefone = input(f"Novo telefone ({contatos[indice]['telefone']}): ")

            if nome:
                contatos[indice]['nome'] = nome
            if email:
                contatos[indice]['email'] = email
            if telefone:
                contatos[indice]['telefone'] = telefone

            print("Contato atualizado com sucesso.\n")
        else:
            print("Indice invalido.\n")
    except ValueError:
        print("Entrada invalida.\n")


def excluir_contato():
    listar_contatos()
    if not contatos:
        return

    try:
        indice = int(input("Digite o indice do contato que deseja excluir: "))
        if 0 <= indice < len(contatos):
            contato_removido = contatos.pop(indice)
            print(f"Contato '{contato_removido['nome']}' removido com sucesso.\n")
        else:
            print("Indice invalido.\n")
    except ValueError:
        print("Entrada invalida.\n")


# Programa principal
while True:
    print("===== Menu =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Atualizar contato")
    print("4 - Excluir contato")
    print("5 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        adicionar_contato()
    elif opcao == "2":
        listar_contatos()
    elif opcao == "3":
        atualizar_contato()
    elif opcao == "4":
        excluir_contato()
    elif opcao == "5":
        print("Saindo...")
        break
    else:
        print("Opcao invalida.\n")