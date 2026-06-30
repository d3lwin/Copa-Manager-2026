import utils

def listar_selecoes(selecoes):
    #Checa se existem seleções
    if len(selecoes) == 0:
        input("Não existem seleções cadastradas!")
    #Se existirem, para cada seleção, mostrar os atributos
    else:
        print("------Seleções da Copa 2026------")
        print("ID;  Nome;  Confederação;  Grupo;  Ranking FIFA;  Titulos")
        for i in selecoes:
            print(f"   {i["id"]};  {i["nome"]};  {i["confederacao"]};  {i["grupo"]};  {i["ranking_fifa"]};  {i["titulos"]}")
        input()


def listar_nomes_selecoes(selecoes):
    #Checa se existem seleções
    if len(selecoes) == 0:
        input("Não existem seleções cadastradas!")
    #Se existirem, para cada seleção, mostrar os atributos
    else:
        print("------Seleções da Copa 2026------")
        for i in selecoes:
            print(f"- {i["nome"]}")


def listar_selecoes_ordenadas(selecoes, atributo):
    #Chama a ordenação de lista e depois a listagem de seleções
    selecoes_ordenadas = utils.ordenar_por_atributo(selecoes, atributo)
    listar_selecoes(selecoes_ordenadas)


def listar_selecoes_filtradas(selecoes, atributo, filtro):
    #Chama a filtragem de lista e depois a listagem de seleções
    selecoes_filtradas = utils.filtrar_por_atributo(selecoes, atributo, filtro)
    listar_selecoes(selecoes_filtradas)


def buscar_selecao_nome(selecoes):
    #Busca seleção por nome ou parte deste
    nome = input("Digite o nome da seleção: ")
    selecoes_filtradas = utils.buscar_por_texto(selecoes, nome, "nome")

    if len(selecoes_filtradas) > 0:
        listar_selecoes(selecoes_filtradas)
    else:
        input("Nenhuma seleção encontrada!")


def cadastrar_selecao(selecoes):
    #Gera o id
    id_selecao = utils.obter_maior_id(selecoes)+1
    #Cria o dicionário já recebendo os atributos
    novo_item = {
        "id":id_selecao,
        "nome": input("Insira o nome da seleção: "),
        "confederacao": input("Insira a confederação: "),
        "grupo": input("Insira o grupo da seleção: "),
        "ranking_fifa": utils.ler_inteiro("Qual o ranking da seleção? "),
        "titulos": utils.ler_inteiro("Quantos títulos tem a seleção? ")}
    
    #Arrumando ranking
    selecoes = atualizar_ranking(selecoes, novo_item["ranking_fifa"])

    #Confirmação antes de limpar a tela
    input()
    selecoes.append(novo_item)
    return selecoes


def selecionar_atributo():
    #Pede o atributo
    atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Nome/ 3 - Confederação/ 4 - Grupo/ 5 - Ranking/ 6 - Títulos)\n")
    #Lista de atributos
    atributos = ["id", "nome", "confederacao", "grupo", "ranking_fifa", "titulos"]
    
    #Verificando validade do atributo e retornando
    while True:
        if atributo-1 < len(atributos):
            return atributos[atributo-1]
        else:
            print("Atributo não existe! Tente novamente")
            atributo = utils.ler_inteiro("Selecione um atributo:\n(1 - ID/ 2 - Nome/ 3 - Confederação/ 4 - Grupo/ 5 - Ranking/ 6 - Tíulos)")
    

def escolher_nome_selecao(selecoes):
    #Lista os nomes das seleções e retorna o id da seleção escolhida
    listar_nomes_selecoes(selecoes)
    selecao = input("Escolha uma seleção: ")
    for i in selecoes:
        if selecao.upper() in i["nome"].upper():
            return i["id"]
        

def escolher_selecao(selecoes):
    #Lista os nomes das seleções e retorna a seleção escolhida
    listar_nomes_selecoes(selecoes)
    selecao = input("Escolha uma seleção: ")
    for i in selecoes:
        if i["nome"] == selecao:
            return i


def atualizar_ranking(selecoes, ranking):
    #Atualiza o ranking ao adicionar uma nova seleção
    ranking_anterior = 0
    novo_ranking = ranking
    selecoes_ordenadas_ranking = utils.ordenar_cres(selecoes, "ranking_fifa")
    for i in selecoes_ordenadas_ranking:
        if i["ranking_fifa"] == ranking_anterior or i["ranking_fifa"] == novo_ranking:
            ranking_anterior = i["ranking_fifa"]
            i["ranking_fifa"] += 1

    return selecoes