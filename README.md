# Projeto CSN - Coleta e Consolidação de Dados via API

## Objetivo

Desenvolver uma solução capaz de consumir dados de uma API REST pública, realizar o processamento das informações obtidas e gerar um arquivo consolidado em Excel.

O projeto foi desenvolvido utilizando duas abordagens:

- Python
- UiPath

---

# Tecnologias Utilizadas

## Python

- Python 3.13
- Requests
- Pandas
- OpenPyXL
- Python Dotenv

## RPA

- UiPath Studio
- HTTP Request
- JSON Deserialize
- DataTable
- Excel Activities

## Testes de API

- Postman

---

# Arquitetura da Solução

## Fluxo Python

```text
API /users
    ↓
Consulta usuários
    ↓
API /posts
    ↓
Consulta posts por usuário
    ↓
Consolidação dos dados
    ↓
Geração do Excel
    ↓
Logs da execução
```

## Fluxo UiPath

```text
HTTP Request (/users)
    ↓
Deserialize JSON
    ↓
Loop usuários
        ↓
        HTTP Request (/posts)
        ↓
        Loop posts
                ↓
                Consolidação DataTable
    ↓
Exportação Excel
```

---

# Estrutura do Projeto

```text
Projeto_CSN_API/

├── python/
│   ├── cliente_api.py
│   ├── consolidacao_dados.py
│   ├── config.py
│   ├── execucao_principal.py
│   ├── gerador_excel.py
│   ├── logger_config.py
│   ├── logs/
│   └── resultado/
│
├── uipath/
│   ├── Main.xaml
│   ├── project.json
│   └── resultado/
│
├── postman/
│   └── Projeto_CSN_API.postman_collection.json
│
├── .env.example
├── requirements.txt
└── README.md
```

---

# Configuração do Ambiente Python

## Instalação das dependências

```bash
pip install -r requirements.txt
```

## Configuração do .env

Criar um arquivo:

```text
.env
```

Utilizando como base:

```text
.env.example
```

Exemplo:

```env
BASE_URL=https://jsonplaceholder.typicode.com
ENDPOINT_USERS=/users
ENDPOINT_POSTS=/posts

LIMITE_USUARIOS=10
TIMEOUT_REQUISICAO=15
```

---

# Execução do Projeto Python

```bash
python execucao_principal.py
```

---

# Saídas Geradas

## Excel

```text
python/resultado/AAAA_MM/
```

Exemplo:

```text
usuarios_posts_consolidado_20260620_170000.xlsx
```

---

## Logs

```text
python/logs/AAAA_MM/
```

Exemplo:

```text
execucao_projeto_csn_20260620_170000.log
```

---

# Tratamento de Erros

A solução contempla:

- Tratamento de timeout
- Tratamento de falhas HTTP
- Tratamento de indisponibilidade da API
- Tratamento global de exceções
- Registro de logs para auditoria

---

# Collections do Postman

Encontra-se no diretório postman/ do projeto.

- PROJETO_CSN_API PUBLICA.postman_collection

---


# Autor

Jhonatan Tomaz