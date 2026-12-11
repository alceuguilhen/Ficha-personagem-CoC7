def preparar_lista_pericias(lista_bruta: list, base_pericias: dict) -> list:
    """
    Lê a lista mista do JSON. Resolve as perícias fixas e abre menus 
    interativos para as escolhas limitadas e livres.
    Retorna uma lista final apenas com os nomes das perícias escolhidas.
    """
    pericias_finais = []

    for item in lista_bruta:
        # 1. PERÍCIA FIXA (Texto direto)
        if isinstance(item, str):
            if item not in pericias_finais: # Evita duplicatas na ficha
                pericias_finais.append(item)

        # 2. PERÍCIA CONDICIONAL (Dicionário)
        elif isinstance(item, dict):
            tipo = item.get("tipo")
            qtd = item.get("quantidade", 1)

            if tipo == "escolha":
                # Fazemos uma cópia da lista de opções para podermos manipular
                opcoes = item.get("opcoes", []).copy()
                print(f"\n✨ A sua ocupação exige que você ESCOLHA {qtd} perícia(s) da lista abaixo:")

                for _ in range(qtd):
                    # Mostramos o menu
                    for i, op in enumerate(opcoes):
                        print(f"[{i}] {op}")

                    # Laço infinito de segurança até ele digitar um número válido
                    while True:
                        escolha = input("Digite o número da perícia: ").strip()
                        if escolha.isdigit() and 0 <= int(escolha) < len(opcoes):
                            # O método .pop() pega o item pela posição e já arranca ele da lista original!
                            pericia_escolhida = opcoes.pop(int(escolha))
                            pericias_finais.append(pericia_escolhida)
                            print(f"✅ '{pericia_escolhida}' adicionada à sua ficha!")
                            break # Quebra o while de validação e vai para a próxima escolha
                        else:
                            print("❌ Escolha inválida. Tente novamente.")

            elif tipo == "livre":
                print(f"\n✨ Você tem direito a {qtd} perícia(s) de LIVRE ESCOLHA!")
                
                # Criamos uma lista com TODAS as perícias da base, tirando as que ele já tem
                todas_pericias = [p for p in base_pericias.keys() if p not in pericias_finais]

                for _ in range(qtd):
                    for i, op in enumerate(todas_pericias):
                        print(f"[{i}] {op}")

                    while True:
                        escolha = input("Digite o número da perícia livre: ").strip()
                        if escolha.isdigit() and 0 <= int(escolha) < len(todas_pericias):
                            pericia_escolhida = todas_pericias.pop(int(escolha))
                            pericias_finais.append(pericia_escolhida)
                            print(f"✅ '{pericia_escolhida}' adicionada à sua ficha!")
                            break
                        else:
                            print("❌ Escolha inválida.")

    return pericias_finais

def distribuir_pontos(pontos: int, pericias_permitidas: list, ficha_atual: dict, base_pericias: dict, titulo: str) -> dict:
    """
    Menu genérico de carrinho de compras. 
    Serve tanto para Ocupação quanto para Interesse Pessoal.
    """
    # 1. Atualizamos a ficha apenas com as perícias novas que o menu atual exige
    for nome in pericias_permitidas:
        if nome not in ficha_atual:
            ficha_atual[nome] = base_pericias.get(nome, 1)

    print("\n" + "="*40)
    print(f" DISTRIBUIÇÃO: {titulo.upper()}")
    print("="*40)

    while pontos > 0:
        print(f"\n🎒 Você tem {pontos} pontos disponíveis.")
        print("Perícias disponíveis para evoluir:")
        
        for i, nome in enumerate(pericias_permitidas):
            valor_atual = ficha_atual[nome]
            print(f"[{i}] {nome} (Atual: {valor_atual}%)")
            
        print("-" * 40)
        escolha = input("Digite o NÚMERO da perícia: ").strip()
        
        if not escolha.isdigit() or int(escolha) < 0 or int(escolha) >= len(pericias_permitidas):
            print("❌ Escolha inválida. Digite o número correspondente.")
            continue
            
        pericia_escolhida = pericias_permitidas[int(escolha)]
        gasto = input(f"Quantos pontos deseja adicionar em '{pericia_escolhida}'? ").strip()
        
        if not gasto.isdigit() or int(gasto) <= 0:
            print("❌ Valor inválido. Digite um número inteiro positivo.")
            continue
            
        gasto = int(gasto)
        
        if gasto > pontos:
            print(f"❌ Você não tem tudo isso! Pontos disponíveis: {pontos}")
            continue
            
        ficha_atual[pericia_escolhida] += gasto
        pontos -= gasto
        
        print(f"✅ {gasto} pontos adicionados em {pericia_escolhida}! Novo valor: {ficha_atual[pericia_escolhida]}%")

    return ficha_atual