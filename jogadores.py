import utils
import selecoes

def listar_jogadores(jogadores, selecoes):
    #Checa se existem jogadores
    if len(jogadores) == 0:
        input("Não existem jogadores cadastrados!")
    else: #Se existirem, para cada jogador, mostrar os atributos
        print("------Jogadores da Copa 2026------")
        print("ID;  Nome;  Seleção;  Posição;  Idade;  Gols")
        for i in jogadores:
            selecao = utils.obter_selecao(selecoes, i["selecao_id"])
            print(f"   {i["id"]};  {i["nome"]};  {selecao};  {i["posicao"]}; {i["idade"]};  {i["gols"]}")
        input()


def listar_jogadores_ordenados(jogadores, selecoes, atributo):
    #Chama a ordenação de lista e depois a listagem de jogadores
    jogadores_ordenados = utils.ordenar_por_atributo(jogadores, atributo)
    listar_jogadores(jogadores_ordenados, selecoes)


def listar_jogadores_filtrados(jogadores, selecoes, atributo, filtro):
    #Chama a filtragem de lista e depois a listagem de jogadores
    if atributo == "selecao_id":
        jogadores_filtrados = filtrar_por_selecao_jogadores(jogadores, selecoes, atributo, filtro)
        listar_jogadores(jogadores_filtrados, selecoes)
    else:
        jogadores_filtrados = utils.filtrar_por_atributo(jogadores, atributo, filtro)


def filtrar_por_selecao_jogadores(lista, lista_selecoes, atributo, filtro):
    #Filtrando por nome da seleção para melhor experiência
    lista_filtrada = []
    for i in lista:
        if filtro in utils.obter_selecao(lista_selecoes, i["selecao_id"]):
            lista_filtrada.append(i)

    return lista_filtrada


def selecionar_atributo():
    #Pede o atributo
    atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Nome/ 3 - Seleção/ 4 - Posição/ 5 - Idade/ 6 - Gols)\n")
    #Lista de atributos
    atributos = ["id", "nome", "selecao_id", "posicao", "idade", "gols"]
    
    #Verificando validade do atributo e retornando
    while True:
        if atributo-1 < len(atributos):
            return atributos[atributo-1]
        else:
            print("Atributo não existe! Tente novamente")
            atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Nome/ 3 - Seleção/ 4 - Posição/ 5 - Idade/ 6 - Gols)\n")


def cadastrar_jogador(jogadores, lista_selecoes):
    #Cria o dicionário já recebendo os atributos
    novo_item = {
        "id":utils.obter_maior_id(jogadores)+1,
        "nome": input("Insira o nome do jogador: "),
        "selecao_id": selecoes.escolher_nome_selecao(lista_selecoes),
        "posicao": input("Insira a posição do jogador: "),
        "idade":utils.ler_inteiro("Insira a idade do jogador: "),
        "gols": utils.ler_inteiro("Quantos gols tem o jogador? ")}
    
    input()
    return novo_item


def buscar_jogador_nome(jogadores, selecoes):
    #Busca jogador por nome ou parte deste
    nome = input("Digite o nome do jogador: ")
    jogadores_filtrados = utils.buscar_por_texto(jogadores, nome, "nome")

    if len(jogadores_filtrados) > 0:
        listar_jogadores(jogadores_filtrados, selecoes)
    else:
        input("Nenhum jogador encontrado!")