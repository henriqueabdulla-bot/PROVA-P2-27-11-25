# GreenEats - Módulo de Gestão de Produtos

## Visão Geral
Sistema Full Stack em Python/Flask para gestão de produtos orgânicos da GreenEats, com integração ao Airtable como banco de dados.

## Arquitetura

### Backend (Python/Flask)
- **app.py**: Servidor principal com todas as rotas da API

### Frontend (HTML/CSS/JS)
- **static/index.html**: Página principal de listagem de produtos
- **static/style.css**: Estilos customizados
- **static/script.js**: Lógica de integração com a API

## Rotas da API

### POST /validar-produto
Valida dados de um produto sem criar. Regras de negócio:
- Título: mínimo 5 caracteres
- Preço: maior que zero
- Categoria: deve ser 'Fruta', 'Legume' ou 'Verdura'

Retorna JSON com campo `valido` (boolean) e `erros` (array) se inválido.

### GET /produtos
Lista todos os produtos armazenados no Airtable.

### POST /produtos
Cria um novo produto no Airtable após validação automática.

## Configuração do Airtable

### Variáveis de Ambiente Necessárias
- `AIRTABLE_API_KEY`: Token de acesso pessoal do Airtable
- `AIRTABLE_BASE_ID`: ID da base do Airtable (começa com "app")
- `AIRTABLE_TABLE_NAME`: Nome da tabela (padrão: "Produtos")

### Estrutura da Tabela no Airtable
Campos necessários:
- `titulo` (Single line text)
- `preco` (Number)
- `categoria` (Single select: Fruta, Legume, Verdura)
- `descricao` (Long text - opcional)

## Como Executar
O servidor Flask roda na porta 5000 com o comando:
```bash
python app.py
```

## Dependências
- Flask
- Flask-CORS
- requests
- gunicorn

## Mudanças Recentes
- **2024-11-27**: Criação inicial do projeto com rotas de validação, CRUD e integração Airtable
