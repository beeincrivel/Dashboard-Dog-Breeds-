"""Leitura e processamento dos dados do projeto de Raças de Cães."""

import csv
from pathlib import Path

# Garante que o Python encontre o CSV na mesma pasta deste script (evita FileNotFoundError)
PASTA = Path(__file__).parent
CAMINHO_CAES = PASTA / "racas-de-caes.csv"
CAMINHO_FAVORITOS = PASTA / "favoritos.csv"
CAMPOS_FAVORITOS = ["raca", "status", "comentario"]


class Racacao: 
     """Representa uma raça de cão e seus atributos principais."""
     
     def __init__(self, dados_raca):
        self.raca = dados_raca.get("raca", "")
        self.tipo_pelo = dados_raca.get("tipo_pelo", "")
        self.comprimento_pelo = dados_raca.get("comprimento_pelo", "")
        self.energia = dados_raca.get("energia", 0)
        self.treinabilidade = dados_raca.get("treinabilidade", 0)
        self.popularidade = dados_raca.get("popularidade", 0)
        self.link = dados_raca.get("link", "")

     def faixa_energia(self):
          return classificar_energia(self.energia)

     def resumo_comparacao(self):
          ranking = f"#{self.popularidade}" if self.popularidade > 0 else "N/A"
          return (
               f"Pelo: {self.tipo_pelo} ({self.comprimento_pelo}) | "
               f"Energia: {self.energia}/5 ({self.faixa_energia()}) | "
               f"Popularidade: {ranking}"
          )

     def __str__(self):
          return f"{self.raca} ({self.tipo_pelo}, energia {self.energia}/5)"

def _obter_campo(raca, chave, padrao=None):
    """Lê um campo de um dicionário ou de um objeto RacaCao."""
    if isinstance(raca, RacaCao):
        return getattr(raca, chave, padrao)
    return raca.get(chave, padrao)

def ler_racas():
    """Lê o CSV de raças de cães e devolve uma lista de dicionários."""
    racas = []
    try:
        with open(CAMINHO_CAES, "r", encoding="utf-8") as ficheiro:
            leitor = csv.DictReader(ficheiro)
            for linha in leitor:
                racas.append(linha)
    except FileNotFoundError:
        print("⚠️ O ficheiro racas-de-caes.csv não foi encontrado na pasta.")
    except Exception as error:
        print("⚠️ Ocorreu um erro na leitura do ficheiro:", error)

    return racas

    """Lê o CSV de raças de cães e devolve uma lista de dicionários."""
    racas = []
    try:
        with open(CAMINHO_CAES, "r", encoding="utf-8") as ficheiro:
            leitor = csv.DictReader(ficheiro)
            for linha in leitor:
                racas.append(linha)
    except FileNotFoundError:
        print("⚠️ O ficheiro racas-de-caes.csv não foi encontrado na pasta.")
    except Exception as error:
        print("⚠️ Ocorreu um erro na leitura do ficheiro:", error)

    return racas

def converter_inteiro(valor):
    """Converte texto numérico para inteiro de forma segura."""
    try:
        return int(valor)
    except (ValueError, TypeError):
        return 0

def preparar_racas(linhas):
    """Converte os campos numéricos das raças lidas do CSV."""
    racas = []
    for linha in linhas:
        raca = {
            "raca": linha.get("raca", ""),
            "tipo_pelo": linha.get("tipo_pelo", ""),
            "comprimento_pelo": linha.get("comprimento_pelo", ""),
            "energia": converter_inteiro(linha.get("energia", 0)),
            "treinabilidade": converter_inteiro(linha.get("treinabilidade", 0)),
            "popularidade": converter_inteiro(linha.get("popularidade_2020", 0)),
            "link": linha.get("link", "")
        }
        racas.append(raca)
    return racas


def converter_inteiro(valor):
    """Converte texto numérico para inteiro de forma segura."""
    try:
        return int(valor)
    except (ValueError, TypeError):
        return 0


def preparar_racas(linhas):
    """Converte os campos numéricos das raças lidas do CSV."""
    racas = []
    for linha in linhas:
        raca = {
            "raca": linha.get("raca", ""),
            "tipo_pelo": linha.get("tipo_pelo", ""),
            "comprimento_pelo": linha.get("comprimento_pelo", ""),
            "energia": converter_inteiro(linha.get("energia", 0)),
            "treinabilidade": converter_inteiro(linha.get("treinabilidade", 0)),
            "popularidade": converter_inteiro(linha.get("popularidade_2020", 0)),
            "link": linha.get("link", "")
        }
        racas.append(raca)
    return racas


def carregar_racas():
    """Lê o CSV e devolve a lista de raças tratadas e prontas para o app."""
    return preparar_racas(ler_racas())


def classificar_energia(energia):
    """Classifica o nível de energia da raça em faixas explicativas."""
    if energia <= 2:
        return "Baixa (Calmo)"
    elif energia == 3:
        return "Média (Moderado)"
    else:
        return "Alta (Energético)"

def obter_extremos_energia(racas):
    """Retorna a menor e a maior energia das raças."""
    if not racas:
        return 0, 0

    energias = [raca["energia"] for raca in racas]

    return min(energias), max(energias)


def calcular_energia_media(racas):
    """Calcula a média do nível de energia de todas as raças."""
    if not racas:
        return 0.0
    soma = sum(raca["energia"] for raca in racas)
    return soma / len(racas)


def encontrar_mais_popular(racas):
    """Encontra a raça com menor número de ranking de popularidade (mais bem colocada)."""
    validas = [r for r in racas if r["popularidade"] > 0]
    if not validas:
        return None
    
    mais_popular = validas[0]
    for raca in validas:
        if raca["popularidade"] < mais_popular["popularidade"]:
            mais_popular = raca
    return mais_popular

def carregar_favoritos():
    """Lê os favoritos do CSV e devolve um dicionário."""
    favoritos = {}

    if not CAMINHO_FAVORITOS.exists():
        return favoritos

    with open(CAMINHO_FAVORITOS, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            favoritos[linha["raca"]] = linha

    return favoritos


def salvar_favorito(raca):
    """Adiciona uma raça aos favoritos, evitando duplicações."""
    favoritos = carregar_favoritos()

    if raca["raca"] in favoritos:
        return False

    arquivo_novo = (
        not CAMINHO_FAVORITOS.exists()
        or CAMINHO_FAVORITOS.stat().st_size == 0
    )

    with open(CAMINHO_FAVORITOS, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITOS)

        if arquivo_novo:
            escritor.writeheader()

        escritor.writerow({
            "raca": raca["raca"],
            "status": "Quero conhecer",
            "comentario": ""
        })

    return True

def gravar_favoritos(favoritos):
    """Regrava o arquivo CSV com os favoritos atualizados."""
    with open(CAMINHO_FAVORITOS, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITOS)
        escritor.writeheader()

        for nome, favorito in favoritos.items():
            escritor.writerow({
                "raca": nome,
                "status": favorito["status"],
                "comentario": favorito["comentario"]
            })


def atualizar_favorito(nome, status, comentario):
    """Atualiza o status e o comentário de um favorito."""
    favoritos = carregar_favoritos()

    if nome not in favoritos:
        return False

    favoritos[nome].update({
        "status": status,
        "comentario": comentario
    })

    gravar_favoritos(favoritos)
    return True

def remover_favorito(nome):
    """Remove uma raça dos favoritos e atualiza o CSV."""
    favoritos = carregar_favoritos()

    if nome not in favoritos:
        return False

    del favoritos[nome]
    gravar_favoritos(favoritos)
    return True

def tipos_pelo_sem_favoritos(racas, favoritos):
    """Identifica tipos de pelo ainda não representados nos favoritos."""
    todos = set()
    favoritados = set()

    for raca in racas:
        tipo = raca["tipo_pelo"]

        if tipo:
            todos.add(tipo)

            if raca["raca"] in favoritos:
                favoritados.add(tipo)

    return todos - favoritados

if __name__ == "__main__":
    # Teste isolado no terminal: execute 'python dados.py'
    lista_racas = carregar_racas()
    print(f"✅ {len(lista_racas)} raças de cães carregadas com sucesso!")
    if lista_racas:
        print("Exemplo da primeira raça:", lista_racas[0])
