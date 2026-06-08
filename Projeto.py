usuarios = {}
# lugar onde fica guardado os usuarios
while True:
    print("Digite 1 para cadastrar um usuário")
    print("Digite 2 fazer login")
    print("Digite 3 para sair")
    while True:
        escolha_s = input("Escolha (1/2/3): ").strip()
        if not escolha_s:
            print("Entrada vazia. Tente novamente.")
            continue
        if not escolha_s.isdigit():
            print("Entrada inválida. Digite 1, 2 ou 3.")
            continue
        escolha = int(escolha_s)
        if escolha in (1, 2, 3):
            break        
    # escolha do usuário para cadastrar, fazer login ou sair

    if escolha == 1:
        usuario = input("Digite o nome do usuário:").strip()
        if not usuario:
            print("Nome de usuário vazio. Tente novamente.")
            continue
        if usuario in usuarios:
            print("Usuário já cadastrado.")
        else:
            senha = input("Digite a senha do usuário:").strip()
            if not senha:
                print("Senha vazia. Tente novamente.")
                continue
            usuarios[usuario] = senha
            print("Usuário cadastrado com sucesso!")
    # cadastro do usuario, verificando se o nome do usuário já existe e se a senha não é vazia, se não for, o usuário é cadastrado
    if escolha == 2:
        usuario = input("Digite o nome do usuário:").strip()
        senha = input("Digite a senha do usuário:").strip()

        if usuario in usuarios and usuarios[usuario] == senha:
            print(f"Bem vindo, {usuario}!")
        else:
            print("Senha ou usuario não encontrado, tente novamente.")
    # login do usuario, verificando se o nome do usuário existe e se a senha corresponde, se sim, o usuário é bem-vindo, caso contrário, uma mensagem de erro é exibida        
    if escolha == 3:
        print("Encerrando o programa.")
        break
