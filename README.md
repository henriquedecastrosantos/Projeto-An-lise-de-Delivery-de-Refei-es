# Análise de Delivery de Refeições

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

## Sobre o projeto

Este projeto apresenta uma análise exploratória de dados de um serviço de delivery de refeições. Utilizando Python e bibliotecas de análise de dados, foram processados registros de pedidos e informações do cardápio para transformar dados brutos em indicadores sobre vendas, receita, itens mais populares e comportamento temporal.

O projeto foi desenvolvido como parte da **Formação em Data Analytics da Rocketseat**.

## Objetivos

- Explorar e compreender os dados de pedidos
- Limpar e tratar valores ausentes
- Criar novas métricas de receita
- Identificar os itens mais vendidos
- Comparar a receita gerada por categoria
- Analisar a evolução das vendas ao longo dos meses
- Calcular indicadores e percentis relevantes

## Tecnologias utilizadas

- **Python**
- **Pandas**
- **NumPy**
- **CSV** como fonte dos dados

## Base de dados

### `pedidos.csv`

Contém os registros individuais dos pedidos:

- `ID_Pedido`
- `Data`
- `Cliente_ID`
- `Item`
- `Quantidade`
- `Preco_Unitario`

### `cardapio.csv`

Contém as informações complementares dos itens:

- `Item`
- `Categoria`
- `Preco_Base`

## Etapas da análise

### 1. Importação e exploração

Os arquivos foram carregados em DataFrames e analisados por meio de métodos como `head()`, `tail()`, `info()` e `describe()`.

### 2. Engenharia de atributos

Foi criada a coluna `Receita_Item`, obtida pela multiplicação do preço unitário pela quantidade vendida em cada pedido.

### 3. Tratamento dos dados

Os valores ausentes da coluna `Quantidade` foram preenchidos pela média da própria coluna. Em seguida, foram removidas as linhas que ainda continham dados ausentes.

### 4. Agregações

Os dados foram agrupados para calcular:

- Receita por item
- Quantidade total vendida por item
- Receita mensal
- Receita por categoria

Também foram utilizados métodos de ordenação para destacar os itens e categorias com melhores resultados.

### 5. Análise temporal

A coluna `Data` foi convertida para o formato datetime e utilizada para criar a coluna `Mes_do_Pedido`. A partir dela, foi analisada a evolução da receita ao longo do ano.

### 6. Integração dos dados

Os registros de pedidos foram relacionados ao cardápio por meio da coluna `Item`, utilizando um merge do tipo `inner join`.

### 7. Filtros e indicadores

Foram aplicados filtros específicos e calculados indicadores como:

- Receita total
- Total de itens vendidos
- Ticket médio
- Quartis de preço unitário
- Quartis de quantidade

## Principais resultados

Após o tratamento dos dados, a análise processou **412 pedidos válidos**.

| Indicador | Resultado |
|---|---:|
| Receita total | R$ 117.982,33 |
| Itens vendidos | 6.547 |
| Ticket médio | R$ 286,36 |

### Top 5 itens por receita

| Item | Receita |
|---|---:|
| Pizza Calabresa | R$ 14.545,57 |
| Pizza Mussarela | R$ 14.148,69 |
| Sushi 8 peças | R$ 11.552,58 |
| Hambúrguer | R$ 10.859,02 |
| Salada Caesar | R$ 9.927,96 |

### Top 5 itens por quantidade

| Item | Quantidade |
|---|---:|
| Hambúrguer | 479 |
| Brownie | 450 |
| Café Expresso | 392 |
| Açaí 300ml | 387 |
| Sushi 8 peças | 363 |

### Receita por categoria

| Categoria | Receita |
|---|---:|
| Salgados | R$ 50.418,00 |
| Oriental | R$ 21.124,20 |
| Doces | R$ 21.011,10 |
| Saudáveis | R$ 16.428,00 |
| Bebidas | R$ 8.746,10 |

## Como executar

1. Clone este repositório:

```bash
git clone https://github.com/henriquedecastrosantos/Projeto-An-lise-de-Delivery-de-Refei-es.git
```

2. Acesse a pasta do projeto:

```bash
cd Projeto-An-lise-de-Delivery-de-Refei-es
```

3. Instale as dependências:

```bash
pip install pandas numpy
```

4. Execute o arquivo principal:

```bash
python projeto.py
```

## Estrutura do projeto

```text
.
├── projeto.py
├── pedidos.csv
├── cardapio.csv
└── README.md
```

## Aprendizados

Durante o projeto, foram praticados conceitos fundamentais de análise de dados, incluindo:

- Manipulação de DataFrames
- Limpeza e tratamento de dados
- Criação de variáveis derivadas
- Agrupamentos e agregações
- Análise temporal
- Operações de merge
- Uso de filtros e consultas
- Cálculo de métricas e percentis

---
