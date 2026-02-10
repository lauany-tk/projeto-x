import json
from datetime import datetime
from pathlib import Path

file = Path("repo/data.json")

def voltar_ao_menu():
    input("\nPressione ENTER para voltar ao menu...")

def inicializar_file():
    file.parent.mkdir(exist_ok=True)

    if not file.exists():
        salvar_dados({"cadastros": [], "consultas": []})
        return

    try:
        dados = carregar_dados()
    except json.JSONDecodeError:
        salvar_dados({"cadastros": [], "consultas": []})
        return

    if "cadastros" not in dados or "consultas" not in dados:
        salvar_dados({"cadastros": [], "consultas": []})


def carregar_dados():
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_dados(dados):
    with open(file, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def criar_cadastro():
    dados = carregar_dados()

    cadastro = {
        "nome": input("Nome: "),
        "cpf": input("CPF: "),
        "idade": int(input("Idade: ")),
        "email": input("E-mail: "),
        "cep": input("CEP: ")
    }

    dados["cadastros"].append(cadastro)
    salvar_dados(dados)
    print("Cadastro criado com sucesso!")

def listar_cadastros():
    dados = carregar_dados()
    if not dados["cadastros"]:
        print("Nenhum cadastro encontrado.")
        return

    for c in dados["cadastros"]:
        print(f"""
Nome: {c['nome']}
CPF: {c['cpf']}
Idade: {c['idade']}
Email: {c['email']}
CEP: {c['cep']}
-------------------------
""")

def atualizar_cadastro():
    dados = carregar_dados()
    cpf = input("Digite o CPF do cadastro que deseja atualizar: ")

    for c in dados["cadastros"]:
        if c["cpf"] == cpf:
            c["nome"] = input("Novo nome: ")
            c["idade"] = int(input("Nova idade: "))
            c["email"] = input("Novo e-mail: ")
            c["cep"] = input("Novo CEP: ")
            salvar_dados(dados)
            return

    print("CPF não encontrado.")
    voltar_ao_menu()

def remover_cadastro():
    dados = carregar_dados()
    cpf = input("Digite o CPF para remover (ou 0 para voltar): ").strip()

    if cpf == "0":
        return

    cadastros_antes = len(dados["cadastros"])
    dados["cadastros"] = [c for c in dados["cadastros"] if c["cpf"] != cpf]

    if len(dados["cadastros"]) == cadastros_antes:
        print("CPF não encontrado.")

    else:
        salvar_dados(dados)
        print("Cadastro removido com sucesso.")

sintomas = {
    1: ("Gripe", "Chá de gengibre com alho ajuda a fortalecer a imunidade."),
    2: ("Dor de cabeça", "Hidratação e descanso são essenciais. faça um chá de gengibre e óleo de hortelã"),
    3: ("Ansiedade", "Chá de camomila pode ajudar."),
    4: ("Dor muscular", "Compressa morna e repouso. faça um chá de gengibre e cúrcuma."),
    5: ("Estresse", "Respiração profunda e pausas ajudam. faça um chá de camomila e melissa (ou erva-cidreira)")
}

def registrar_consulta(cpf, sintoma):
    dados = carregar_dados()

    consulta = {
        "cpf": cpf,
        "sintoma": sintoma,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    dados["consultas"].append(consulta)
    salvar_dados(dados)

def consultar_sintoma():
    cpf = input("Digite seu CPF (ou 0 para voltar): ").strip()
    if cpf == "0":
        return

    print("\nLista de sintomas disponíveis:")
    for numero, dados in sintomas.items():
        print(f"{numero} - {dados[0]}")

    print("0 - Voltar ao menu")

    try:
        escolha = int(input("\nDigite o número do sintoma: "))
    except ValueError:
        print("Entrada inválida.")
        voltar_ao_menu()
        return

    if escolha == 0:
        return

    if escolha not in sintomas:
        print("Opção inválida.")
        voltar_ao_menu()
        return

    nome_sintoma = sintomas[escolha][0]
    orientacao = sintomas[escolha][1]

    print("\nOrientação:")
    print(orientacao)

    registrar_consulta(cpf, nome_sintoma)
    voltar_ao_menu()


def ultimas_consultas():
    dados = carregar_dados()
    cpf = input("Digite seu CPF (ou 0 para voltar): ").strip()

    if cpf == "0":
        return

    consultas_usuario = [
        c for c in dados["consultas"] if c["cpf"] == cpf
    ]

    if not consultas_usuario:
        print("\nVocê ainda não realizou nenhuma consulta.")
        print("Faça uma consulta primeiro para visualizar o histórico.")
        voltar_ao_menu()
        return

    consultas_usuario.reverse()

    print("\nÚltimas consultas:")
    for c in consultas_usuario:
        print(f"{c['data']} - {c['sintoma']}")


def menu():
    inicializar_file()

    while True:
        print("""
1 - Criar cadastro
2 - Listar cadastros
3 - Atualizar cadastro
4 - Remover cadastro
5 - Consultar sintoma
6 - Ver últimas consultas
0 - Sair
""")

        opcao = input("Escolha: ")

        match opcao:
            case "1":
                criar_cadastro()
            case "2":
                listar_cadastros()
            case "3":
                atualizar_cadastro()
            case "4":
                remover_cadastro()
            case "5":
                consultar_sintoma()
            case "6":
                ultimas_consultas()
            case "0":
                print("Encerrando...")
                break
            case _:
                print("Opção inválida.")

menu()
