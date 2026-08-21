import os;
# os.path.dir -> retorna o nome do caminho de diretório do arquivo. 
# os.path.abspath -> retorna uma versão absoluta normalizada do nome do caminho  

def buscarArquivo(nome_arquivo, diretorio=None):
    if diretorio is None:
        diretorio = os.path.expanduser("~")

    for raiz, pastas, arquivos in os.walk(diretorio):
        if nome_arquivo in arquivos:
            return os.path.join(raiz, nome_arquivo)
    return None

def leitor(nome_arquivo, endcoding = "utf-8"):

    diretorio = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(diretorio, nome_arquivo)

    if not os.path.isfile(caminho):
        print(f"'{nome_arquivo}' não está na pasta do script. Buscando no sistema...")

        encontrado = buscarArquivo(nome_arquivo)
        if encontrado is None:
            return (f"Erro: o arquivo {nome_arquivo} não foi encontrado.")
        caminho = encontrado

        with open (caminho, 'r', encoding= endcoding) as arquivoAberto:
            return arquivoAberto.read()

nome_arquivo = input("Informe o nome do arquivo que deseja ler: ")

print(leitor(nome_arquivo))
