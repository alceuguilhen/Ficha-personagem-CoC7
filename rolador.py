import random

def rolar_d6(quantidade_dados: int) -> int:
    """Rola uma quantidade X de dados de 6 faces e retorna a soma total."""
    rolagens = [random.randint(1,6) for _ in range(quantidade_dados)]
    return sum(rolagens)

def gerar_atributos_base() -> dict:
    """
    Rola e calcula os 8 atributos principais do Chamado de Cthulhu 7e.
    Retorna um dicionário com as siglas e os valores multiplicados por 5.
    """
    atributos = {}

    atributos['FOR'] = rolar_d6(3) * 5
    atributos['CON'] = rolar_d6(3) * 5
    atributos['DES'] = rolar_d6(3) * 5
    atributos['APA'] = rolar_d6(3) * 5
    atributos['POD'] = rolar_d6(3) * 5

    atributos['TAM'] = (rolar_d6(2) + 6) * 5
    atributos['INT'] = (rolar_d6(2) + 6) * 5
    atributos['EDU'] = (rolar_d6(2) + 6) * 5

    return atributos

def calcular_atributos_derivados(atributos_base: dict) -> dict:
    """
    Recebe os atributos base rolados e calcula os derivados (PV, PM, Sanidade, Dano, Corpo).
    Retorna um dicionário com esses novos dados.
    """

    derivados = {}

    # O operador '//' no Python divide e já arredonda para baixo automaticamente!
    derivados['PV'] = (atributos_base['CON'] + atributos_base['TAM'] // 10)
    derivados['PM'] = atributos_base['POD'] // 5
    derivados['Sanidade'] = atributos_base['POD']
    
    # Lógica do Bônus de Dano e Corpo (Baseado na tabela oficial da 7e)
    soma_fisica = atributos_base['POD'] + atributos_base['TAM']

    if soma_fisica <= 64:
        derivados['Dano'] = '-2'
        derivados['Corpo'] = -2
    elif soma_fisica <= 84:
        derivados['Dano'] = '-1'
        derivados['Corpo'] = -1
    elif soma_fisica <= 124:
        derivados['Dano'] = '0'
        derivados['Corpo'] = 0
    elif soma_fisica <= 164:
        derivados['Dano'] = '+1'
        derivados['Corpo'] = 1
    else:
        derivados['Dano'] = '+2'
        derivados['Corpo'] = 2

    return derivados

def calcular_pontos_ocupacao(formula_str: str, atributos_base: dict) -> int:
    """
    Transforma a fórmula de texto do JSON (ex: 'EDU * 4') em código matemático,
    usando os atributos gerados para calcular os Pontos de Ocupação.
    """
    # 1. Criamos a "salinha fechada" (Dicionário de contexto)
    # Ensinamos para a salinha o que é a função max()
    ambiente_seguro = {
        "max": max,
        "min": min
    }
    
    # 2. Despejamos todos os atributos lá dentro (FOR, DES, EDU, etc)
    ambiente_seguro.update(atributos_base)
    
    # 3. Pedimos para o Python resolver a conta matemática dentro dessa salinha
    try:
        # __builtins__: None desliga o resto do Python, mantendo o eval seguro
        pontos = eval(formula_str, {"__builtins__": None}, ambiente_seguro)
        
        return int(pontos) # Retornamos a pontuação cravada como inteiro
    
    except Exception as erro:
        print(f"Erro ao calcular a fórmula '{formula_str}': {erro}")
        return 0