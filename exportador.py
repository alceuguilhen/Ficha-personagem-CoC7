def salvar_ficha_txt(nome_personagem: str, ocupacao: str, atributos: dict, derivados: dict, pericias: dict):
    """
    Cria um arquivo .txt formatado com todos os dados do investigador.
    """
    # Troca espaços por underline para evitar problemas no nome do arquivo
    nome_arquivo = f"Ficha_{nome_personagem.replace(' ', '_')}.txt"
    
    # Abrimos o arquivo no modo 'w' (write/escrever). Se não existir, ele cria!
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        arquivo.write("="*50 + "\n")
        arquivo.write(f" INVESTIGADOR: {nome_personagem.upper()}\n")
        arquivo.write(f" OCUPAÇÃO: {ocupacao}\n")
        arquivo.write("="*50 + "\n\n")
        
        arquivo.write("--- ATRIBUTOS BASE ---\n")
        arquivo.write(f"FOR: {atributos['FOR']:02d}  |  CON: {atributos['CON']:02d}  |  TAM: {atributos['TAM']:02d}\n")
        arquivo.write(f"DES: {atributos['DES']:02d}  |  APA: {atributos['APA']:02d}  |  INT: {atributos['INT']:02d}\n")
        arquivo.write(f"POD: {atributos['POD']:02d}  |  EDU: {atributos['EDU']:02d}\n\n")
        
        arquivo.write("--- ATRIBUTOS DERIVADOS ---\n")
        arquivo.write(f"Pontos de Vida (PV): {derivados['PV']}\n")
        arquivo.write(f"Pontos de Magia (PM): {derivados['PM']}\n")
        arquivo.write(f"Sanidade Inicial: {derivados['Sanidade']}\n")
        arquivo.write(f"Corpo (Build): {derivados['Corpo']}\n")
        arquivo.write(f"Bônus de Dano: {derivados['Dano']}\n\n")
        
        arquivo.write("--- PERÍCIAS ---\n")
        # A função nativa sorted() organiza a lista em ordem alfabética automaticamente
        for nome, valor in sorted(pericias.items()):
            arquivo.write(f"- {nome}: {valor}%\n")
            
        arquivo.write("\n" + "="*50 + "\n")
        arquivo.write(" Ficha gerada automaticamente pelo Python!\n")
        arquivo.write("="*50 + "\n")
        
    print(f"\n💾 SUCESSO! A ficha foi salva e está pronta para o mestre no arquivo: '{nome_arquivo}'")