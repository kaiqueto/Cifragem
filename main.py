import os;
import string;
import random;
# os.path.dirname -> retorna o nome do caminho de diretório do arquivo. -> os.path.dirname('/home/user/file.txt') => /home/user
# os.path.abspath -> retorna uma versão absoluta normalizada do nome do caminho  -> os.path.abspath('file.txt') => /home/user/file.txt
# os.path.join -> junta um ou mais componentes de caminho de forma inteligente ->os.path.join(pasta, subtpasta, arquivo) => pas/subtpasta/arquivo
# endocoding -> é o padrão de codificação de caracteres para ler o arquivo, como UTF-8, ASCII, etc.

def buscarArquivo(nome_arquivo, diretorio=None):
    if diretorio is None:
        diretorio = os.path.expanduser("~")

    for raiz, pastas, arquivos in os.walk(diretorio):
        if nome_arquivo in arquivos:
            return os.path.join(raiz, nome_arquivo)
    return None

def leitor(nome_arquivo, endcoding = "utf-8"):

    diretorio = os.path.dirname(os.path.abspath(__file__)) # -> Retorna o diretorio pai do caminho do arquivo absoluto 
    caminho = os.path.join(diretorio, nome_arquivo)
    # caminho_local = os.path.join(diretorio, nome_arquivo)

    # candidatos = [caminho_local] if os.path.isfile(caminho_local) else[]

    # if not candidatos:
    #     print(f"O arquivo não está na pasta. Buscando no sistema...")
    #     candidatos = buscarArquivo(nome_arquivo)
    # if not candidatos:
    #     return None
    
    # for caminho in candidatos:
    #     print(f"Debug: lendo o arquivo em caminho: {caminho}")
    #     try:
    #         with open (caminho, 'r', encoding= endcoding) as arquivoAberto:
    #             return arquivoAberto.read()   
    #     except Exception: #Exception vai capturar qualquer erro que aparecer
    #         print(f"Aviso: Não foi possível ler o arquivo. Tentendo próxima opção...")
    #         break

    if not os.path.isfile(caminho):
        print(f"'{nome_arquivo}' não está na pasta do script. Buscando no sistema...")

        encontrado = buscarArquivo(nome_arquivo)
        if encontrado is None:
            print((f"Erro: o arquivo {nome_arquivo} não foi encontrado."))
            return None
        
        caminho = encontrado
    print(f"Debug: lendo o arquivo em caminho: {caminho}")

    with open (caminho, 'r', encoding= endcoding) as arquivoAberto:
        return arquivoAberto.read()

def escritor(nome_arquivo_saida, metodo, conteudo, encoding="utf-8"):
    caminho_saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), nome_arquivo_saida)

    with open(caminho_saida, 'w', encoding=encoding) as arquivo_saida:
        arquivo_saida.write(conteudo)
    print(f"Arquivo '{nome_arquivo_saida}' criado com sucesso usando o método '{metodo}'."  )

    return caminho_saida

def nomearArquivo(nome_arquivo, metodo):
    nome, extensao = os.path.splitext(nome_arquivo) #divide o nome do arquivo em nome e extensão
    return f"{nome}_{metodo}{extensao}"

def menu():
    metodos = {
        "1": "Inversão",
        "2": "Deslocamento",
        "3": "Substituição",
    }

    print("Escolha o método de cifragem:")
    for key, value in metodos.items():
        print(f"{key}. {value}")

    tentativas = 3
    while tentativas > 0:

        escolha = input("\n\nDigite o número do método desejado: ")
        if escolha not in metodos:
            tentativas -= 1
            print("Escolha inválida, informe um número válido. Número de tentativas restantes: ", tentativas)
        else:
            return metodos[escolha]  

    return None

def cifrarInversao(texto):
    textoinvertido = texto[::-1]
    return textoinvertido

def decifrarInversao(texto_cifrado):
    textoinvertido = texto_cifrado[::-1]
    return textoinvertido

def deslocar_letras(mensagem):
    mensagem = mensagem.lower()

    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    deslocamento_letra = int(input("Digite um valor para deslocamento de 0 a 27:"))

    while deslocamento_letra < 0 or deslocamento_letra > 27:
        print("Opaa, deslocamento inválido...")
        deslocamento_letra = int(input("Digite um valor de 0 a 27: "))

    resultado = []

    for letra in mensagem:
        if letra in alfabeto:
            numero = alfabeto.index(letra) + 1
            numero = numero + deslocamento_letra

            if numero > 26:
                numero = numero % 26

            letra_deslocada = alfabeto[numero - 1]
            resultado.append(letra_deslocada)

        else:
            resultado.append(letra)

    mensagem_cifrada = ''.join(resultado)
    return mensagem_cifrada

def criar_mascara():
    alfabeto = string.ascii_uppercase

    # Cria uma cópia do alfabeto
    mascara = list(alfabeto)

    random.seed(8)  # Inicializa o gerador de números aleatórios com base no tempo atual

    # Embaralha aleatoriamente
    random.shuffle(mascara)

    return dict(zip(alfabeto, mascara))

def cifrar_mensagem(mensagem, mascara):
    resultado = ""

    for caractere in mensagem:

        # Letras maiúsculas
        if caractere.upper() in mascara:

            substituto = mascara[caractere.upper()]

            # Mantém minúsculas como minúsculas
            if caractere.islower():
                substituto = substituto.lower()

            resultado += substituto

        else:
            # Mantém espaços, números e pontuação
            resultado += caractere

    return resultado

def aplicarCifra (metodo, texto):
    if metodo == "Inversão":
        return cifrarInversao(texto)
    elif metodo == "Deslocamento":
        return deslocar_letras(texto)
    elif metodo == "Substituição":
        mascara = criar_mascara()
        print("Máscara de Substituição")
        print(string.ascii_uppercase)
        print("".join(mascara[letra] for letra in string.ascii_uppercase))
        return cifrar_mensagem(texto, mascara)
    else:
        ValueError(f"Método desconhecido: {metodo}")

if __name__ == "__main__":
    print("Bem-vindo ao programa de cifragem!")

    nome_arquivo = input("Informe o nome do arquivo que deseja ler: ")

    conteudo = leitor(nome_arquivo)

    if conteudo is None:
        print(f"Erro: o arquivo {nome_arquivo} não foi encontrado.")
        
    else:
        metodo = menu()

        if metodo is None:
            print("Número de tentativas esgotado!")
        else:
            print(f"\n\nO método escolhido foi {metodo}.")

            texto_cifrado = aplicarCifra(metodo, conteudo)

            print("\n\nMensagem original: ", conteudo)
            print("\n\nMensagem cifrada: ", texto_cifrado)

        arquivo_saida = nomearArquivo(nome_arquivo, metodo)  
        caminho_final = escritor(arquivo_saida, metodo, texto_cifrado)      


