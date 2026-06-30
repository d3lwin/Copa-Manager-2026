import utils

def cadastrar_partida(partidas, selecoes):
    #Cria o dicionário já recebendo os atributos
    novo_item = {
        "id":utils.obter_maior_id(partidas)+1,
        "selecao_casa_id": utils.escolher_nome_selecao(selecoes),
        "selecao_fora_id": utils.escolher_nome_selecao(selecoes),
        "gols_casa": utils.ler_inteiro("Quantos gols feitos pela seleção de casa? "),
        "gols_fora": utils.ler_inteiro("Quantos gols feitos pela seleção de fora? "),
        "fase": input("Insira a fase da partida: ")}
    
    input()
    return novo_item


def listar_partidas(partidas, selecoes):
    #Checa se existem partidas
    if len(partidas) == 0:
        input("Não existem jogadores cadastrados!")
    #Se existirem, para cada seleção, mostrar os atributos
    else:
        print("------Partidas da Copa 2026------")
        for i in partidas:
            selecao_casa = utils.obter_selecao(selecoes, i["selecao_casa_id"])
            selecao_fora = utils.obter_selecao(selecoes, i["selecao_fora_id"])
            print(f"{selecao_casa} {i["gols_casa"]} x {i["gols_fora"]} {selecao_fora} ({i["fase"]})")
        input()


def listar_partidas_ordenadas(partidas, selecoes, atributo):
    #Chama a ordenação de lista e depois a listagem de partidas
    partidas_ordenadas = utils.ordenar_por_atributo(partidas, atributo)
    listar_partidas(partidas_ordenadas, selecoes)


def selecionar_atributo():
    #Pede o atributo
    atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Seleção de casa/ 3 - Seleção de fora/ 4 - Gols casa/ 5 - Gols fora/ 6 - Fase)\n")
    #Lista de atributos
    atributos = ["id", "selecao_casa_id", "selecao_fora_id", "gols_casa", "gols_fora", "fase"]
    
    #Verificando validade do atributo e retornando
    while True:
        if atributo-1 < len(atributos):
            return atributos[atributo-1]
        else:
            print("Atributo não existe! Tente novamente")
            atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Seleção de casa/ 3 - Seleção de fora/ 4 - Gols casa/ 5 - Gols fora/ 6 - Fase)\n")


def exibir_tabela_classificacao(partidas, selecoes):
    #Mapeando relacionamentos entre seleções e partidas
    selecoes_mapeadas = []
    for i in selecoes:
        selecoes_mapeadas.append(calcular_estatisticas(i, partidas))

    #Obtendo grupos
    grupos = obter_grupos(selecoes_mapeadas)

    #Iterando nos grupos e imprimindo a tabela de cada um
    for i in grupos:
        print(f"-----Classificação Grupo {i}------")
        print("Pos  Selecao  P  V  E  D  GP  GC  SG")
        pos = 1
        for x in utils.ordenar_decres(selecoes_mapeadas, "pontos"):
            if x["grupo"] == i:
                print(montar_string_selecao(x, pos))
                pos += 1
        print("(P=Pontos, V/E/D=Vitorias/Empates/Derrotas, GP/GC=Gols Pro/Contra, SG=Saldo)")
    
    input()
    

def calcular_estatisticas(selecao, partidas):
    #Recebe uma seleção e partidas e calcula as estatísticas
    pontos = 0 #v = 3/ e = 1/ d = 0
    vitorias = 0
    empates = 0
    derrotas = 0
    gols_pro = 0
    gols_contra = 0
    saldo = 0

    #Contabilizando gols e vitórias/derrotas/empates
    for i in partidas:
        if selecao["id"] == i["selecao_casa_id"]:
            gols_pro += i["gols_casa"]
            gols_contra +=i["gols_fora"]
            if i["gols_casa"] > i["gols_fora"]:
                vitorias += 1
            elif i["gols_fora"] > i["gols_casa"]:
                derrotas += 1
            else:
                empates += 1
        elif selecao["id"] == i["selecao_fora_id"]:
            gols_pro += i["gols_fora"]
            gols_contra +=i["gols_casa"]
            if i["gols_casa"] > i["gols_fora"]:
                derrotas += 1
            elif i["gols_fora"] > i["gols_casa"]:
                vitorias += 1
            else:
                empates += 1

    #Montando dicionário
    return monta_dicionario_estatisticas(selecao, pontos, vitorias, empates, derrotas, gols_pro, gols_contra, saldo)


def monta_dicionario_estatisticas(selecao, pontos, vitorias, empates, derrotas, gols_pro, gols_contra, saldo):
    #Recebe todos os atributos das estatísticas de uma seleção
    #e retorna um dicionário delas
    return {
        "selecao" : selecao["nome"],
        "pontos" : vitorias*3 + empates,
        "vitorias" : vitorias,
        "empates" : empates,
        "derrotas" : derrotas,
        "gols_pro" : gols_pro,
        "gols_contra" : gols_contra,
        "saldo" : gols_pro - gols_contra,
        "grupo" : selecao["grupo"]
    }

def obter_grupos(selecoes):
    #Verifica os grupos onde houve jogos e retorna uma lista de grupos
    grupos = []
    for i in selecoes:
        if i["grupo"] not in grupos:
            grupos.append(i["grupo"])
    
    return grupos


def montar_string_selecao(x, pos):
    #Recebe uma seleção e monta a string com as estatísticas
    return f"{pos}º  {x["selecao"]}  {x["pontos"]}  {x["vitorias"]}  {x["empates"]}  {x["derrotas"]}  {x["gols_pro"]}  {x["gols_contra"]} {x["saldo"]}"