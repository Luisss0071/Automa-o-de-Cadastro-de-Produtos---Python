# Automação de Cadastro de Produtos

Script em Python para automatizar o cadastro em lote de produtos a partir de um arquivo CSV, utilizando `PyAutoGUI`, `webbrowser` e variáveis de ambiente para proteger credenciais.

## Funcionalidades

- Abertura automática do sistema no navegador padrão (`webbrowser`).
- Login automático utilizando credenciais carregadas de um arquivo `.env`.
- Leitura segura do arquivo CSV com `csv.DictReader` e caminhos relativos com `pathlib`.
- Cadastro automatizado de cada produto com tratamento para campos vazios ou ausentes (como `obs`).
- Validações prévias (*fail fast*) para garantir que o `.env` e o arquivo CSV existem antes de iniciar o navegador.
- Parada de emergência ativada (`FAILSAFE = True`).

## Estrutura do Projeto

```text
.
├── data/
│   └── produtos.csv
├── utils/
│   └── get_mouse_position.py
├── .env.example
├── .gitignore
├── automation.py
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

## Tecnologias Utilizadas

- Python 3
- [PyAutoGUI](https://pyautogui.readthedocs.io/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- Bibliotecas nativas: `csv`, `os`, `pathlib`, `time`, `webbrowser`

## Como Configurar e Executar

1. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure as variáveis de ambiente:**
   Copie o arquivo `.env.example`, renomeie a cópia para `.env` e preencha com seus dados:
   ```env
   APP_EMAIL=seu_email@exemplo.com
   APP_PASSWORD=sua_senha
   ```

4. **Verifique o arquivo CSV:**
   Certifique-se de que o arquivo `data/produtos.csv` existe com as colunas esperadas:
   `codigo,marca,tipo,categoria,preco_unitario,custo,obs`

5. **Execute a automação:**
   ```bash
   python main.py
   ```

## Ajustes Importantes

- **Velocidade de cadastro:** se os produtos estiverem sendo cadastrados rápido demais (fazendo o formulário perder cliques ou pular campos), aumente o valor de `PAUSE_FAST` no arquivo `config.py` (por exemplo, de `0.1` para `0.3` ou `0.5`).
- **Tempo de carregamento da página:** caso sua internet ou o site demorem mais para abrir, aumente `PAUSE_LOADING` em `config.py`.
- **Resolução da tela:** se os cliques caírem fora dos campos no seu monitor, execute o script da pasta `utils/` (`python utils/get_mouse_position.py`) para capturar as coordenadas corretas do mouse e atualize `EMAIL_FIELD_POSITION` e `FIRST_FIELD_REGISTER_POSITION` em `config.py`.
- **Parada de emergência:** para interromper a automação a qualquer momento, mova rapidamente o cursor do mouse para o canto superior esquerdo da tela.

## Créditos e Evolução do Projeto

A ideia inicial e o site de treinamento utilizados neste projeto foram inspirados em uma aula ao vivo de Python da **Hashtag Treinamentos** (professor Lira).

A partir da proposta original, o código foi **totalmente reescrito e refatorado** para fins de estudo e portfólio, substituindo o uso de `pandas` por bibliotecas nativas (`csv` e `pathlib`), modularizando a arquitetura (`config.py`, `automation.py`, `main.py` e `utils/`), adicionando proteções de credenciais com `.env` e incluindo validações prévias (*fail fast*).