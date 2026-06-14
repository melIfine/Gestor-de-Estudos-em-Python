import json
#variáveis
sobre = "ABOUT"
sair = "QUIT"
adicionar = "ADD"
lista_comando = "LIST"
modificar = "UPDATE"
deletar = "DELETE"
lista = []

#funções

# carregar dados do JSON
def carregar_dados():
    try:
       with open("portfolio.json", "r", encoding="utf-8") as arquivo:
            lista = json.load(arquivo)
            return lista
    except FileNotFoundError:
        print("Arquivo não encontrado. Uma nova lista será criada.")
        return []
    except json.JSONDecodeError:
        print("ERRO: arquivo corrompido ou vazio.")
        return []

# salvar dados no JSON
def salvar_dados(lista):
    with open("portfolio.json", "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, indent=4, ensure_ascii=False)

#procura na lista
def procurar_conteudo(nome,lista):
    for elemento in lista:
        if elemento["nome"] == nome:
            return elemento
    return None

#adionar conteudo
def adicionar_conteudo(lista):
    try:
        conteudo = int(input("Digite quantos assuntos quer estudar: "))
    except ValueError:
        print("ERRO: formato inválido.")
        return
    if conteudo <= 0:
        print("Quantidade inválida.")
        return

    for i in range(conteudo):
        conteudo_nome = input("Nomeie seu estudo: ")
        cadastro = {
            "nome": conteudo_nome,
            "historico": [],
            "concluido": False
        }
        lista.append(cadastro)

        print(f"{conteudo_nome} foi cadastrado!")

#lista
def lista_estudos(lista):
    if not lista:
        print("Não há nenhuma, favor adicionar com o comando 'ADD'!")
    else:
        print("Estudos atuais")
        for elemento in lista:
            print("detalhes:")
            for chave, valor in elemento.items():
                print("f{chave}: {valor}")

#atualização
def atualizar_estudos(lista):
    nome_modificar = input("Qual conteúdo deseja modificar? ")
    conteudo = procurar_conteudo(nome_modificar, lista)
    if conteudo is not None:
        novo_nome = input("Nomeie o novo conteúdo: ")
        conteudo["nome"] = novo_nome
        status = input("Você já começou a estudar ele? (1 = sim / 2 = não): ")
        if status == "1":
            conteudo["concluido"] = True
        else:
            conteudo["concluido"] = False

        #data
        data = input("Qual a data de hoje? ")
        conteudo["historico"].append((data, novo_nome))
        print("Conteúdo atualizado com sucesso!!")
    else:
        print("não encontrei esse conteúdo, tentar outro nome!")  

#deletar
def deletar_conteudo(lista):
    nome_deletar = input("Qual conteúdo deseja deletar? ")
    conteudo = procurar_conteudo(nome_deletar, lista)
    if conteudo is not None:
        lista.remove(conteudo)
        print(f"{nome_deletar} foi removido com sucesso!!")
    else:
     print("Não encontrei esse conteúdo, tentar outro nome!!")

#about
def mostrar_sobre():
  print("Gestor de Estudo Japonês - Mellany Finelli")

#opções de comando
print("")
print("O que faremos hoje?")
print("1 - LIST")
print("2 - UPDATE")
print("3 - ADD")
print("4 - DELETE")
print("5 - ABOUT")
print("6 - QUIT")

#loop principal

while True:
 print("")
 comando = input("Digite um comando: ").upper()
 print("")

#erro
 if(
    comando != sobre
    and comando != sair
    and comando != adicionar
    and comando != lista_comando
    and comando != modificar
    and comando != deletar):
    print("ERRO: comando desconhecido")
    continue

#about
 if comando == sobre:
    mostrar_sobre()
 
#add
 elif comando == adicionar:
   adicionar_conteudo(lista)

#list
 elif comando == lista_comando:
   lista_estudos(lista)

#update
 elif comando == modificar:
   atualizar_estudos(lista)

#delete
 elif comando == deletar:
   deletar_conteudo(lista)

#quit
 elif comando == sair:
   print("Saindo...")
   print("またね!!")
 break