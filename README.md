# 📊 Análise de Vendas de E-commerce

## 🎯 Objetivo
Analisar dados de vendas de um e-commerce fictício com o objetivo de extrair métricas de negócio, identificar o desempenho por categoria de produtos e avaliar a evolução da receita ao longo do tempo.

## 📁 Estrutura do Projeto
```
ecommerce-analise-vendas/
│
├── data/
│   └── vendas.csv
├── src/
│   └── analise_vendas.py
├── outputs/
│   ├── receita_por_categoria.png
│   └── receita_mensal.png
├── README.md
└── requirements.txt
```

## 📌 Perguntas Respondidas
- Qual a receita total do período?
- Qual o faturamento por categoria de produto?
- Qual o ticket médio por pedido?
- Como a receita evoluiu mês a mês?

## 📈 Principais Métricas
- **Receita total:** R$ 9.550,00  
- **Total de pedidos:** 8  
- **Ticket médio:** R$ 1.193,75  

## 📊 Visualizações
- Gráfico de barras da receita por categoria  
- Gráfico de linha da receita mensal  

Os gráficos são gerados automaticamente e salvos na pasta `outputs/`.

## 🛠️ Tecnologias Utilizadas
- Python 3
- Pandas
- Matplotlib
- VS Code

## ▶️ Como Executar o Projeto

1. Clone este repositório
2. Instale as dependências:
```
pip install -r requirements.txt
```
3. Execute o script:
```
python src/analise_vendas.py
```

## 🧠 Aprendizados
- Manipulação e análise de dados com Pandas
- Criação de métricas de negócio (receita, ticket médio)
- Agrupamentos e análise temporal
- Geração de gráficos com Matplotlib
- Organização de projetos de dados

---

📌 Projeto desenvolvido para fins de estudo e composição de portfólio como Analista de Dados.
