# --- Organizador de arquivos:

import os
import shutil # --- útil para copiar, mover e remover arquivos e diretórios.

def carregar_arquivos(caminho_da_pasta):

    diretorios = {
        ".pdf": "Documentos",
        ".docx": "Documentos",
        ".jpg": "Imagens",
        ".png": "Imagens",
        ".mp4": "Videos",
        ".zip": "Compactados"
    }

# --- Entrar na pasta desejada
    os.chdir(caminho_da_pasta) # --- em Python cria um novo diretório em um caminho especificado. Se o diretório já existir, um FileExistsError é gerado.


# --- Listar todos os arquivos da pasta
    arquivos = os.listdir()

    for arquivo in arquivos:

        # --- Pular pastas (queremos somente arquivos)
        if os.path.isdir(arquivo):
            continue

        nome, extensao = os.path.splitext(arquivo) # --- Quebra o nome do arquivo no último ponto final ('arquivo' '.pdf') 

        if extensao in diretorios:
            
            pasta_destino = diretorios[extensao]
            # --- Garante que a pasta existe no Windows
            os.makedirs(pasta_destino, exist_ok=True)

            novo_nome = f'organizado_{nome}{extensao}'
            # --- Unimos a pasta com o novo nome
            destino_completo = os.path.join(pasta_destino, novo_nome)

            # --- mostra onde ela está(arquivo) e para onde ela vai(pasta_destino)
            shutil.move(arquivo, destino_completo)
            print(f"Movendo o arquivo {arquivo} para a pasta {destino_completo}")

        else:
            if extensao != '':
                pasta_outros = 'outros'.lower()
                os.makedirs(pasta_outros, exist_ok=True)
                shutil.move(arquivo, os.path.join(pasta_outros, arquivo))
                print(f"Movendo {arquivo} para 'outros'")



carregar_arquivos(caminho_da_pasta=r'c:\Users\lucas\Downloads')