# 📊 Sistema de Gerenciamento de Compras

Sistema desenvolvido em Django para gerenciamento de compras, fornecedores, materiais e produtos com geração automática de orçamentos.

## 🚀 Tecnologias Utilizadas

- **Python 3.12+**
- **Django 6.0.5**
- **SQLite3** (banco de dados)
- **Bootstrap 5** (estilização)
- **HTML5/CSS3**

## 📋 Funcionalidades

### Cadastros
- ✅ **Fornecedores** - Gerenciamento completo de fornecedores
- ✅ **Materiais** - Cadastro de materiais/produtos
- ✅ **Compras** - Registro de compras com múltiplos produtos
- ✅ **Produtos** - Itens vinculados a cada compra

### Recursos Especiais
- 🔄 **Cálculo Automático** - Subtotal calculado em tempo real
- 💰 **Totalizador** - Valor total da compra atualizado automaticamente
- 🖨️ **Orçamento** - Geração de orçamento para impressão
- 📱 **Design Responsivo** - Interface adaptável a diferentes dispositivos

## 🏗️ Estrutura do Projeto
CALCULADORA_DJANGO/
├── base/ # Aplicação principal
│ ├── migrations/ # Migrações do banco de dados
│ ├── templates/ # Templates HTML
│ │ └── base/
│ │ ├── base.html # Template base
│ │ └── orcamento.html # Template do orçamento
│ ├── init.py
│ ├── admin.py # Configuração do admin
│ ├── apps.py # Configuração do app
│ ├── models.py # Modelos de dados
│ ├── urls.py # URLs do app
│ └── views.py # Views do sistema
├── core/ # Configuração do projeto
│ ├── init.py
│ ├── settings.py # Configurações do Django
│ ├── urls.py # URLs principais
│ └── wsgi.py # Configuração WSGI
├── static/ # Arquivos estáticos (CSS, JS, imagens)
├── templates/ # Templates globais
├── db.sqlite3 # Banco de dados
├── manage.py # Gerenciador do Django
└── README.md # Documentação

## 📦 Modelos de Dados

### Fornecedor
| Campo | Tipo | Descrição |
|-------|------|-------------|
| id | AutoField | Identificador único |
| nome | CharField | Nome do fornecedor |

### Material
| Campo | Tipo | Descrição |
|-------|------|-------------|
| id | AutoField | Identificador único |
| nome | CharField | Nome do material |

### Compra
| Campo | Tipo | Descrição |
|-------|------|-------------|
| id | AutoField | Identificador único |
| Fornecedor | ForeignKey | Fornecedor da compra |
| nota_fiscal | CharField | Número da nota fiscal |
| data | DateField | Data da compra |
| valor_compra | DecimalField | Valor total da compra |

### Produto
| Campo | Tipo | Descrição |
|-------|------|-------------|
| id | AutoField | Identificador único |
| material | ForeignKey | Material do produto |
| preco | DecimalField | Preço unitário |
| quantidade | DecimalField | Quantidade comprada |
| subtotal | DecimalField | Subtotal calculado |
| compra | ForeignKey | Compra vinculada |


