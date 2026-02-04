import json

#  cadastro: nome, cpf, idade, email, cep
# ----------------------------------------#

nome = input("Digite seu nome: ")
cpf = input("Digite seu CPF: ")
idade = int(input("Digite sua idade: "))
email = input("Digite seu E-Mail: ")
cep = input("Digite seu CEP: ")

hash_map_cadastro = {
    "nome": nome,
    "cpf": cpf,
    "idade": idade,
    "email": email,
    "cep": cep,
}

hash_map_sintomas = {
    "gripe": "Integredientes do chá:\n - Gengibre: anti-inflamatório, analgesico e digestivo.\n - Alho: Rico em propriedades que ajudam no sistema imunológico.",
    "Dor de cabeça": ""
}

with open("repo/data.json", "w") as f:
    data = json.dumps(hash_map_cadastro, indent=4, ensure_ascii=False)
    f.write(data)
    f.close()

print("""
-----------------------------------------
# olá, segue abaixo a lista de sintomas #
-----------------------------------------
""")

lista = ["Gripe" , "Dor de cabeça", "Ansiedade", "Dor muscular", "Cólica", "Estresse", "Diarreia", "Dores cronicas", "Inflamações"]

list_option = ["O que fazer na seguinte situação?", "Medicamentos naturais"]

def questionario():
    for n in range(0, len(lista)):
        print(f"{n+1} / {lista[n]}")
    user_sintoma = input("\nQual seu sintoma: ")
    for l in lista:
        usr_to_lwr = user_sintoma.lower()
        if (usr_to_lwr.__contains__(l.lower())):
            showSintoma(hash_map_sintomas[usr_to_lwr])
            break;
        else:
            print(f"Não existe '{user_sintoma}' de sintoma no nosso banco de dados, procure o médico(a) mais próximo(a)")
    if user_sintoma.__contains__("q"):
        return

def showSintoma(str_sintoma):
    print(str_sintoma);

questionario()

# with open("repo/data.json", "r") as f:
#     data = json.load(f)
#     print(data)
#     f.close()

