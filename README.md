# 🐶 Dashboard de Raças de Cães

Dashboard interativo desenvolvido em Python com a biblioteca Streamlit para exploração, filtragem e comparação de dados de raças de cães do American Kennel Club (AKC).

## Integrantes: 
- Brenda
- Danilo

## Funcionalidades da Aplicação

1. **Métricas Gerais em Tempo Real:**
   * Total de raças cadastradas na base de dados.
   * Média geral do nível de energia das raças.
   * Identificação da raça mais popular com base no ranking de 2020.

2. **Pesquisa e Filtros Dinâmicos:**
   * Campo de busca interativa por nome da raça.
   * Filtro avançado por tipo de pelo.

3. **Comparador de Raças Lado a Lado:**
   * Ferramenta interativa que permite selecionar duas raças e comparar diretamente as suas características (tipo de pelo, comprimento, nível de energia, treinabilidade e popularidade) em formato de tabela lado a lado.

4. **Gerenciamento de Favoritos:**
   - Permite salvar raças favoritas em arquivo CSV sem duplicações.
   - Padronização de acompanhamento com `status` (ex.: *"Quero conhecer"*) e `comentario`.


---

Na entrega **M3**, o módulo de dados foi refatorado para **Programação Orientada a Objetos (POO)** mantendo compatibilidade com estruturas em dicionário:

- **Classe `RacaCao`:** encapsula os atributos e comportamentos de cada raça (`__init__`, `__str__` e `resumo_comparacao`).
- **Acesso Unificado (`_obter_campo`):** abstrai a leitura de atributos e chaves para que as funções analíticas funcionem tanto com objetos `RacaCao` quanto com dicionários (`dict`).
- **Normalização e Tratamento Seguro:** conversão protegida de valores numéricos (`converter_inteiro`) e leitura segura dos arquivos CSV com valores padrão para campos ausentes.

---

## Estrutura do Projeto
* `app.py`: Código principal responsável pela interface gráfica, métricas, filtros e pela tabela comparativa no Streamlit.
* `dados.py`: Módulo responsável pela leitura segura do ficheiro CSV, tratamento de dados, conversões e cálculos estatísticos.
* `racas-de-caes.csv`: Base de dados oficial contendo as características das raças.
* `favoritos.csv`: Arquivo CSV utilizado para armazenar as raças favoritadas, status e comentários.

---

## Como executar

Abra o terminal na pasta do projeto.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## Base de dados: `racas-de-caes.csv`

- **Fonte original:** [American Kennel Club](https://www.akc.org/dog-breeds/), coletado por [KKakey](https://github.com/kkakey/dog_traits_AKC)
- **Obtido via:** [TidyTuesday 2022-02-01](https://github.com/rfordatascience/tidytuesday/tree/main/data/2022/2022-02-01)

| Coluna | Exemplos de valores |
|---|---|
| `raca` | `Retrievers (Labrador)`, `French Bulldogs` |
| `tipo_pelo` | `Double`, `Smooth`, `Wiry`, `Curly` |
| `comprimento_pelo` | `Short`, `Medium`, `Long` |
| `afeto_familia`, `bom_com_criancas`, `bom_com_outros_caes`, `queda_pelo`, `energia`, `latidos`, `treinabilidade` | de `1` (pouco) a `5` (muito) |
| `popularidade_2020` | `1` = raça mais registrada nos EUA em 2020 |
| `link` | página da raça no site da AKC |
| `imagem` | ilustração da raça (URL) |

