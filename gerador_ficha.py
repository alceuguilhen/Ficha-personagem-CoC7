import json

def carregar_banco_dados(caminho_arquivo: str) -> dict:
    """Abre o arquivo JSON e retorna os dados como um dicionário Python."""
    try:
        # Abre o arquivo em modo de leitura ('r') com formatação de acentos (utf-8)
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            banco_dados = json.load(arquivo)
            return banco_dados
    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
        return {}

def buscar_ocupacao(nome_ocupacao: str, banco_dados: dict) -> dict:
    """Busca uma ocupação pelo nome. Retorna o dicionário da ocupação ou None se não achar."""
    lista_ocupacoes = banco_dados.get("ocupacoes", [])
    
    # Percorre a lista de ocupações
    for ocupacao in lista_ocupacoes:
        # Compara ignorando maiúsculas/minúsculas
        if ocupacao["nome"].lower() == nome_ocupacao.lower():
            return ocupacao
            
    return None