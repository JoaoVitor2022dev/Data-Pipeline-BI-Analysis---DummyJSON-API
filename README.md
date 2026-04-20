# 📊 Pipeline de Dados de Vendas (API → SQL Server → Power BI)

## 🚀 Sobre o Projeto
Este projeto tem como objetivo construir um pipeline de dados completo, realizando a extração de dados de uma API pública, transformação e carga em um banco de dados SQL Server, com continuidade para análise e visualização no Power BI.

---

## 🔹 Etapa 1: Extração e Carga (Python + API + SQL Server)

### 📥 Fonte de Dados
- API pública: https://dummyjson.com/carts

### ⚙️ Tecnologias utilizadas
- Python
- requests
- pyodbc
- dotenv
- deep_translator

### 🔄 Processo
1. Consumo da API de vendas
2. Leitura e estruturação do JSON
3. Tradução dos nomes dos produtos (EN → PT)
4. Inserção dos dados no SQL Server

### 🗄️ Estrutura do Banco

#### Tabela: PEDIDOS
- id
- user_id
- total
- total_quantidade

#### Tabela: ITENS_PEDIDO
- pedido_id
- produto_id
- nome_produto
- preco
- quantidade
- total

---

## 🔹 Etapa 2: SQL Server (Em desenvolvimento 🚧)

### 🎯 Objetivo
Transformar os dados brutos em informações analíticas.

### 📌 Planejamento
- Criação de Views analíticas
- Aplicação de ETL no banco
- Limpeza e padronização dos dados
- Criação de métricas como:
  - Faturamento total
  - Ticket médio
  - Produtos mais vendidos
  - Quantidade por usuário

---

## 🔹 Etapa 3: Power BI (Em desenvolvimento 🚧)

### 📊 Objetivo
Criar dashboards interativos para análise de vendas.

### 📌 Planejamento
- Conexão com SQL Server
- Criação de medidas (DAX)
- Construção de dashboards com:
  - Faturamento
  - Volume de pedidos
  - Ranking de produtos
  - Análise por usuário

---

## 🔐 Segurança
- Uso de variáveis de ambiente (.env) para proteger dados sensíveis (credenciais do banco)

---

## 📌 Próximos Passos
- Implementar controle de duplicidade no banco
- Adicionar tratamento de erros no pipeline
- Melhorar performance das inserções
- Evoluir para arquitetura ETL mais robusta

---

## 🧠 Objetivo Profissional
Este projeto faz parte da minha jornada para me tornar um Analista/Cientista de Dados, aplicando conceitos de:
- Engenharia de Dados
- Modelagem de Dados
- Business Intelligence

---

## 🔐 LGPD e Privacidade de Dados

Este projeto segue boas práticas relacionadas à Lei Geral de Proteção de Dados, garantindo o uso responsável das informações.

### 📌 Aplicações no projeto
- Utilização de dados provenientes de API pública (sem dados pessoais sensíveis)
- Armazenamento de informações apenas para fins analíticos
- Uso de variáveis de ambiente (.env) para proteger credenciais do banco de dados
- Não exposição de dados sensíveis no código-fonte ou repositório

### 🎯 Boas práticas adotadas
- Minimização de dados: coleta apenas do necessário para análise
- Segurança: proteção de acessos ao banco de dados
- Transparência: dados utilizados apenas para fins educacionais e analíticos

### ⚠️ Observação
Este projeto utiliza dados fictícios para fins de estudo, não envolvendo dados reais de usuários.

---

## 👨‍💻 Autor
João Mocambite
