# Importamos as funções nos outros arquivos
from gerador_ficha import carregar_banco_dados, buscar_ocupacao
from rolador import gerar_atributos_base, calcular_atributos_derivados, calcular_pontos_ocupacao
from distribuidor import preparar_lista_pericias, distribuir_pontos
from exportador import salvar_ficha_txt

print("=== GERADOR DE FICHAS: CHAMADO DE CTHULHU 7E ===\n")

# Perguntamos o nome do investigador no início do programa
nome_jogador = input("Digite o nome do seu Investigador: ").strip()
if not nome_jogador:
    nome_jogador = "Desconhecido"

# 1. CARREGANDO O BANCO DE DADOS
banco_coc = carregar_banco_dados("dados_coc.json")

# 2. ROLANDO OS DADOS DO PERSONAGEM
print("🎲 Rolando atributos...")
ficha_atributos = gerar_atributos_base()
ficha_derivados = calcular_atributos_derivados(ficha_atributos)

# 3. ESCOLHENDO A OCUPAÇÃO
profissao_escolhida = "Detetive Policial"
dados_profissao = buscar_ocupacao(profissao_escolhida, banco_coc)

# 4. CALCULANDO E DISTRIBUINDO OS PONTOS
if dados_profissao:
    formula = dados_profissao['formula_pontos']
    pontos_ocupacao = calcular_pontos_ocupacao(formula, ficha_atributos)
    pontos_interesse = ficha_atributos['INT'] * 2
    
    print("\n--- RESUMO DO INVESTIGADOR ---")
    print(f"Ocupação: {dados_profissao['nome']}")
    print(f"FOR: {ficha_atributos['FOR']} | DES: {ficha_atributos['DES']} | EDU: {ficha_atributos['EDU']} | INT: {ficha_atributos['INT']} | POD: {ficha_atributos['POD']} | TAM: {ficha_atributos['TAM']} | APA: {ficha_atributos['APA']} | CON: {ficha_atributos['CON']}")
    print(f"PV: {ficha_derivados['PV']} | PM: {ficha_derivados['PM']} | Sanidade: {ficha_derivados['Sanidade']}")
    print(f"Bônus de Dano: {ficha_derivados['Dano']}")
    
    print("\n--- PONTOS PARA GASTAR ---")
    print(f"🎒 Pontos de Ocupação: {pontos_ocupacao} (Fórmula: {formula})")
    print(f"🧠 Pontos de Interesse: {pontos_interesse}")
    
    print("\n--- PREPARANDO PERÍCIAS ---")
    pericias_selecionadas = preparar_lista_pericias(dados_profissao['pericias'], banco_coc['pericias_base'])
    
    # 1. Criamos a ficha do zero
    ficha_do_personagem = {}
    
    # 2. Rodada 1: Gastando Pontos de Ocupação
    ficha_do_personagem = distribuir_pontos(
        pontos=pontos_ocupacao, 
        pericias_permitidas=pericias_selecionadas, 
        ficha_atual=ficha_do_personagem, 
        base_pericias=banco_coc['pericias_base'],
        titulo="Pontos de Ocupação"
    )
    
    # 3. Rodada 2: Gastando Pontos de Interesse
    todas_as_pericias_do_jogo = list(banco_coc['pericias_base'].keys())
    
    ficha_do_personagem = distribuir_pontos(
        pontos=pontos_interesse, 
        pericias_permitidas=todas_as_pericias_do_jogo, 
        ficha_atual=ficha_do_personagem, 
        base_pericias=banco_coc['pericias_base'],
        titulo="Pontos de Interesse Pessoal"
    )
    
    # 4. Imprimindo o resultado final absoluto!
    print("\n" + "="*40)
    print("📋 FICHA FINAL DE PERÍCIAS:")
    print("="*40)
    for nome, valor in ficha_do_personagem.items():
        print(f"{nome}: {valor}%")
        
    # 5. EXPORTAÇÃO
    salvar_ficha_txt(
        nome_personagem=nome_jogador,
        ocupacao=dados_profissao['nome'],
        atributos=ficha_atributos,
        derivados=ficha_derivados,
        pericias=ficha_do_personagem
    )
else:
    print(f"❌ Erro: Profissão '{profissao_escolhida}' não encontrada.")