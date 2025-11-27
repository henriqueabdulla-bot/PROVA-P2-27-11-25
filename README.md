
# GreenEats - Módulo de Gestão de Produtos

## 📋 Sobre o Projeto
Sistema Full Stack para gestão de produtos orgânicos da GreenEats, desenvolvido com Python/Flask (backend) e HTML/CSS/JavaScript (frontend), com integração ao Airtable.

## 🔧 Configuração do Airtable

### Passo 1: Criar uma conta no Airtable
1. Acesse [airtable.com](https://airtable.com) e crie uma conta gratuita
2. Crie uma nova Base (Workspace)

### Passo 2: Criar a tabela de Produtos
1. Na sua Base, crie uma tabela com o nome **"Produtos"** (exatamente este nome)
2. Configure os seguintes campos (colunas):

| Nome do Campo | Tipo do Campo | Obrigatório |
|---------------|---------------|-------------|
| `titulo` | Single line text | Sim |
| `preco` | Number (formato: Decimal, 2 casas) | Sim |
| `categoria` | Single select (opções: Fruta, Legume, Verdura) | Sim |
| `descricao` | Long text | Não |

### Passo 3: Obter as credenciais
1. **API Key**: Acesse [airtable.com/account](https://airtable.com/account) e gere um Personal Access Token
2. **Base ID**: Na URL da sua Base, copie o código que começa com `app` (ex: `appXXXXXXXXXXXXXX`)

### Passo 4: Configurar no Replit
1. Clique na aba **Secrets** (ícone de cadeado) no Replit
2. Adicione as seguintes variáveis:
   - `AIRTABLE_API_KEY`: Seu token de acesso
   - `AIRTABLE_BASE_ID`: O ID da sua Base
   - `AIRTABLE_TABLE_NAME`: `Produtos`

3. Reinicie o servidor (clique no botão Run)

## 🏗️ Arquitetura da API

### Modelo de Dados
A entidade **Produto** possui os seguintes campos:
- `id` (string): Identificador único do produto (gerado automaticamente)
- `titulo` (string): Nome do produto (mínimo 5 caracteres)
- `preco` (number): Preço do produto (deve ser > 0)
- `categoria` (string): Categoria do produto (Fruta, Legume ou Verdura)
- `descricao` (string): Descrição detalhada do produto (opcional)

### Endpoints da API (CRUD Completo)

#### 1. POST /validar-produto
Valida os dados de um produto sem criar no banco.

**Regras de Validação:**
- Título: obrigatório
- Preço: deve ser maior que zero
- Categoria: deve ser 'Fruta', 'Legume' ou 'Verdura'

**Request Body:**
```json
{
  "titulo": "Maçã Gala",
  "preco": 8.99,
  "categoria": "Fruta",
  "descricao": "Maçãs frescas orgânicas"
}
```

**Response (Sucesso):**
```json
{
  "valido": true,
  "mensagem": "Produto válido!"
}
```

**Response (Erro):**
```json
{
  "valido": false,
  "erros": [
    "O título deve ter pelo menos 5 caracteres.",
    "O preço deve ser maior que zero."
  ]
}
```

#### 2. GET /produtos
Lista todos os produtos cadastrados.

**Response:**
```json
[
  {
    "id": "recXXXXXXX",
    "titulo": "Maçã Gala Orgânica",
    "preco": 8.99,
    "categoria": "Fruta",
    "descricao": "Maçãs frescas cultivadas sem agrotóxicos"
  }
]
```

#### 3. POST /produtos
Cria um novo produto (valida automaticamente antes de criar).

**Request Body:**
```json
{
  "titulo": "Banana Prata",
  "preco": 6.90,
  "categoria": "Fruta",
  "descricao": "Bananas maduras no ponto"
}
```

**Response:**
```json
{
  "sucesso": true,
  "mensagem": "Produto criado com sucesso!",
  "produto": {
    "id": "recYYYYYYY",
    "titulo": "Banana Prata",
    "preco": 6.90,
    "categoria": "Fruta",
    "descricao": "Bananas maduras no ponto"
  }
}
```

#### 4. PUT /produtos/{id}
Atualiza um produto existente.

**Request Body:**
```json
{
  "titulo": "Maçã Gala Premium",
  "preco": 9.99,
  "categoria": "Fruta",
  "descricao": "Maçãs selecionadas premium"
}
```

**Response:**
```json
{
  "sucesso": true,
  "mensagem": "Produto atualizado com sucesso!",
  "produto": { ... }
}
```

#### 5. DELETE /produtos/{id}
Remove um produto do sistema.

**Response:**
```json
{
  "sucesso": true,
  "mensagem": "Produto deletado com sucesso!"
}
```

## 🚀 Como Executar

1. Execute o servidor Flask (clique no botão Run)

2. Acesse a interface web em: http://localhost:5000

## 🎨 Frontend

A integração frontend está implementada em `static/script.js` usando `fetch API`:
- Carregamento de produtos no evento `DOMContentLoaded`
- Formulário para criação de novos produtos
- Atualização via botão "Atualizar Lista"
- Exibição de produtos de demonstração quando Airtable não configurado
- Tratamento de erros e estados de loading

## 📦 Tecnologias
- **Backend:** Python, Flask, Requests
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Banco de Dados:** Airtable (opcional - usa dados demo se não configurado)
