📁 File Organizer Python
📖 Sobre o Projeto
Este é um script de automação desenvolvido em Python para resolver um problema comum de produtividade: a desorganização da pasta de "Downloads" ou "Desktop".

O script percorre um diretório específico, identifica a extensão de cada arquivo e o move para uma subpasta categorizada (Documentos, Imagens, Vídeos, etc.). Se o arquivo não for reconhecido, ele é movido para uma pasta chamada outros.

🚀 Funcionalidades
Mapeamento por Extensão: Organiza automaticamente arquivos .pdf, .docx, .jpg, .png, .mp4 e .zip.

Prevenção de Erros: Verifica se a pasta destino existe antes de mover e ignora diretórios já existentes.

Padronização de Nomes: Adiciona o prefixo organizado_ aos arquivos processados para fácil identificação.

Pasta 'Outros': Garante que nenhum arquivo seja deixado para trás, movendo extensões desconhecidas para uma pasta genérica.

🛠️ Tecnologias Utilizadas
O projeto utiliza apenas bibliotecas nativas do Python, demonstrando o poder da biblioteca padrão:

os: Para manipulação de caminhos e diretórios do sistema.

shutil: Para operações de alto nível em arquivos (mover/copiar).

📋 Como usar
Clonar o repositório:

Bash
git clone https://github.com/seu-usuario/file-organizer-python.git
Configurar o caminho:
No arquivo organizador.py, altere a chamada da função para o caminho que deseja organizar:

Python
carregar_arquivos("C:/Users/SeuUsuario/Downloads")
Executar o script:

Bash
python organizador.py
🧠 Conceitos de ADS Aplicados
Este projeto serviu para consolidar conhecimentos em:

Dicionários (Hash Maps): Para mapeamento rápido de extensões.

Manipulação de Strings: Uso de f-strings e desestruturação de tuplas.

Tratamento de Arquivos: Operações de I/O (Entrada e Saída) no sistema operacional.

Estruturas de Decisão e Repetição: Lógica de filtragem e iteração sobre coleções.