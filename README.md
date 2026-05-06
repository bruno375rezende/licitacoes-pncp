# Coletor de Licitações Públicas - PNCP

Projeto em Python para consultar contratações públicas no **Portal Nacional de Contratações Públicas (PNCP)**, filtrar por palavra-chave e exportar os resultados para **CSV** e **Excel**.

> Objetivo: automatizar a coleta e organização de oportunidades de licitação/contratação pública.

## Tecnologias

- Python
- Requests
- Pandas
- OpenPyXL
- API pública do PNCP

## Funcionalidades

- Consulta de contratações publicadas no PNCP por período
- Paginação automática dos resultados
- Filtro por palavra-chave no objeto da contratação
- Exportação para CSV e Excel
- Tratamento de erros de conexão e retorno da API

## Estrutura

```txt
licitacoes-pncp/
├── src/
│   └── licitacoes_pncp/
│       ├── __init__.py
│       ├── main.py
│       └── pncp_client.py
├── data/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
└── README.md
```

## Como rodar

1. Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/licitacoes-pncp.git
cd licitacoes-pncp
```

2. Crie e ative o ambiente virtual:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute uma busca:

```bash
python -m src.licitacoes_pncp.main --data-inicial 20260501 --data-final 20260506 --palavra-chave notebook
```

Os arquivos serão salvos na pasta `data/`.

## Exemplos de uso

Buscar licitações relacionadas a tecnologia:

```bash
python -m src.licitacoes_pncp.main --data-inicial 20260501 --data-final 20260506 --palavra-chave tecnologia
```

Buscar licitações relacionadas a móveis:

```bash
python -m src.licitacoes_pncp.main --data-inicial 20260501 --data-final 20260506 --palavra-chave móveis
```

Buscar sem filtro de palavra-chave:

```bash
python -m src.licitacoes_pncp.main --data-inicial 20260501 --data-final 20260506
```

## Responsabilidades desenvolvidas no projeto

- Consumo de API pública com Python
- Tratamento de dados JSON
- Paginação de resultados
- Filtro de dados por termo de interesse
- Exportação estruturada para CSV/Excel
- Organização do projeto para publicação no GitHub

## Observação

O projeto usa dados públicos do Portal Nacional de Contratações Públicas. Dependendo da disponibilidade da API, alguns períodos podem retornar poucos ou nenhum resultado.
