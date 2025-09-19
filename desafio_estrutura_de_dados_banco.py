import textwrap

def menu():
    menu = """\n
    ================ MENU ================
    [1]\tDepositar dinheiro
    [2]\tFazer saque
    [3]\tMostrar extrato
    [4]\tCriar nova conta
    [5]\tVer contas
    [6]\tCadastrar cliente
    [0]\tSair
    => """
    return input(textwrap.dedent(menu))

def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito:\tR$ {valor:.2f}\n"
        print("\n=== Depósito concluído! ===")
    else:
        print("\n@@@ Erro: valor inválido. @@@")

    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    passou_saldo = valor > saldo
    passou_limite = valor > limite
    passou_saques = numero_saques >= limite_saques

    if passou_saldo:
        print("\n@@@ Você não tem saldo suficiente. @@@")

    elif passou_limite:
        print("\n@@@ O valor solicitado ultrapassa o limite. @@@")

    elif passou_saques:
        print("\n@@@ Limite de saques atingido. @@@")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque feito com sucesso! ===")

    else:
        print("\n@@@ Valor informado é inválido. @@@")

    # agora retornamos também o número atualizado de saques
    return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Nenhuma movimentação realizada." if not extrato else extrato)
    print(f"\nSaldo atual:\tR$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    cpf = input("Digite o CPF (apenas números): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe cliente com esse CPF! @@@")
        return

    nome = input("Nome completo: ")
    data_nascimento = input("Data de nascimento (dd-mm-aaaa): ")
    endereco = input("Endereço (rua, número - bairro - cidade/UF): ")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

    print("=== Cliente cadastrado com sucesso! ===")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("CPF do cliente: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n=== Conta aberta com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\n@@@ Cliente não encontrado, operação cancelada! @@@")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            Conta:\t\t{conta['numero_conta']}
            Cliente:\t{conta['usuario']['nome']}
        """
        print("=" * 100)
        print(textwrap.dedent(linha))

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu().strip()            # <-- .strip() remove espaços que possam quebrar a comparação
        # print(repr(opcao))  # <-- (opcional) descomente pra ver exatamente o que você digitou

        if opcao == "1":
            try:
                valor = float(input("Valor do depósito: "))
            except ValueError:
                print("\n@@@ Entrada inválida. Digite um número. @@@")
                continue

            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "2":
            try:
                valor = float(input("Valor do saque: "))
            except ValueError:
                print("\n@@@ Entrada inválida. Digite um número. @@@")
                continue

            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )

        elif opcao == "3":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "6":
            criar_usuario(usuarios)

        elif opcao == "4":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "5":
            listar_contas(contas)

        elif opcao == "0":
            print("Até logo! :)")
            break

        else:
            print("Opção inválida, tente de novo.")

if __name__ == "__main__":
    main()
