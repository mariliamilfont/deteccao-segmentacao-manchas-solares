# Limiarização e Morfologia Matemática na Segmentação de Manchas Solares

Estudo exploratório com implementação de algoritmos em Python, desenvolvido para a disciplina de Processamento de Imagens do curso de Ciência da Computação da Universidade Estadual do Ceará (UECE), em 2026.

## Objetivo

Investigar o efeito da combinação de limiarização e operações morfológicas na detecção e segmentação automática de regiões candidatas a manchas solares em imagens de disco completo.

As técnicas de processamento foram implementadas em funções próprias, utilizando operações aritméticas, manipulação de matrizes e percursos de vizinhança. O OpenCV é utilizado apenas para a leitura das imagens. O projeto emprega processamento digital de imagens clássico, sem treinamento de modelos de aprendizado de máquina.

## Tecnologias

- Python 3 e Jupyter — execução e processamento em lote no VS Code; Google Colab é opcional.
- NumPy — operações numéricas e matriciais.
- OpenCV — leitura de imagens.
- Matplotlib — visualização de imagens, histogramas e gráficos.
- Pandas — organização dos resultados e exportação de dados.
- `collections.deque` — filas para busca em largura (BFS), da biblioteca padrão do Python.

## Organização sugerida do repositório

```text
.
├── README.md
├── notebooks/     # Notebooks definitivos (.ipynb)
├── dataset/       # Três imagens solares (.jpeg)
├── resultados/    # Figuras, gráficos e tabelas dos experimentos
└── artigo/        # Artigo científico em PDF
```

## Como executar

### Processar automaticamente as imagens do dataset

O script `processar_dataset.py` executa as células de análise do notebook para cada imagem encontrada em `dataset/`, sem precisar alterar o nome no código. Cada imagem recebe uma pasta própria em `resultados/`, evitando que arquivos sejam sobrescritos.

1. Abra a pasta do projeto no VS Code e instale as extensões **Python** e **Jupyter**.
2. Crie e ative um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy opencv-python matplotlib pandas ipykernel
```

3. Coloque as imagens em `dataset/`.
4. No terminal do projeto, execute:

```bash
python processar_dataset.py
```

As figuras, tabelas, imagens processadas e arquivos ZIP ficam em `resultados/<nome-da-imagem>/`.

### Executar o notebook para uma imagem

Abra `Detecção_e_Segmentação_de_Manchas_Solares (1).ipynb` no VS Code, selecione o kernel do ambiente virtual e execute as células na ordem. A célula de carregamento está configurada para `dataset/mancha1.jpeg`; ajuste esse caminho somente se quiser analisar uma imagem individual diferente.

O notebook também pode ser aberto no [Google Colab](https://colab.research.google.com/), mas o processamento em lote descrito acima é destinado à execução local no VS Code.

O notebook definitivo não depende dos arquivos temporários de referência `.npz` usados durante o desenvolvimento. Não são necessários pesos de modelos nem treinamento prévio.

## Etapas do processamento

| Bloco | Etapa |
| --- | --- |
| 1 e 1.1 | Importação das bibliotecas e implementação das funções próprias |
| 2–4 | Carregamento, conversão para RGB e escala de cinza, histograma |
| 5 | Filtragem gaussiana, Otsu, ajuste de polaridade e máscara do disco solar |
| 6–7 | Máscara interna e histograma da região analisada |
| 7.1–7.2 | Correção de intensidade e análise de entropia de Shannon |
| 8–9 | Teste de limiares e segmentação binária invertida |
| 10–16 | Elemento estruturante, operações morfológicas e comparação visual |
| 17–17.2 | Comparação dos tamanhos dos elementos estruturantes |
| 18–19 | Extração, desenho e sobreposição de contornos |
| 20–21.2 | Indicadores quantitativos e gráficos |
| 22 | Visualização geral das etapas de processamento |

## Algoritmos implementados

- Conversão BGR–RGB e escala de cinza com aritmética inteira.
- Histograma de 256 níveis e método de Otsu.
- Filtragem gaussiana separável, com tratamento de bordas por reflexão.
- Rastreamento de contornos, cálculo de área e perímetro, circularidade e preenchimento por BFS.
- Limiarização binária e binária invertida.
- Elementos estruturantes elípticos, erosão, dilatação, abertura e fechamento por mínimo e máximo.
- Entropia de Shannon.
- Componentes conectados com conectividade de oito vizinhos, retângulo delimitador e desenho de contornos por rasterização de segmentos (Bresenham).

## Parâmetros experimentais

| Parâmetro | Valor ou estratégia |
| --- | --- |
| Suavização inicial | Gaussiano 5 × 5 |
| Identificação do disco | Otsu e ajuste automático de polaridade |
| Seleção de contorno | Área superior a 5% e inferior a 85% da imagem; circularidade superior a 0,7 |
| Margem interna | Aproximadamente 5% do raio equivalente |
| Correção de intensidade | Gaussiano com sigma igual a 10% do raio; fator de normalização 180 |
| Limiares avaliados | 90, 95, 100, 105, 110 e 115 |
| Limiar adotado | 100, binário invertido |
| Elementos estruturantes | Elípticos 3 × 3, 5 × 5 e 7 × 7 |
| Configuração final | Fechamento elíptico 3 × 3 |
| Entropia | Calculada antes e após a correção, na mesma máscara interna |

## Dataset

| Imagem | Resolução | Fundo | Fonte |
| --- | --- | --- | --- |
| 1 | 1024 × 1024 | Escuro | [NASA SVS — The Big Sunspot of 2014](https://svs.gsfc.nasa.gov/4246/) |
| 2 | 1600 × 1600 | Claro | [Ricardo Cardoso Reis — Sol, 28/10/2003](https://www.casadasciencias.org/imagem/6733) |
| 3 | 1600 × 1600 | Escuro | [NASA SDO/HMI](https://sdo.gsfc.nasa.gov/) — Quick-Look Continuum, 05/03/2012, 04:30 UTC |

As imagens pertencem às respectivas fontes. Consulte as condições de uso e atribuição antes de redistribuí-las. O endereço da terceira imagem corresponde à página geral da missão, não ao arquivo específico.

## Resultados

### Entropia de Shannon

| Imagem | Antes (bits) | Depois (bits) | Redução |
| --- | ---: | ---: | ---: |
| 1 | 6,6158 | 4,8484 | 26,71% |
| 2 | 6,1146 | 3,8801 | 36,54% |
| 3 | 4,6478 | 4,4721 | 3,78% |

### Limiarização isolada versus fechamento 3 × 3

| Imagem | Pixels: limiarização | Pixels: fechamento | Componentes: limiarização | Componentes: fechamento | Variação da área |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1220 | 1367 | 61 | 40 | +12,05% |
| 2 | 1625 | 1636 | 17 | 16 | +0,68% |
| 3 | 506 | 547 | 32 | 25 | +8,10% |

O fechamento 3 × 3 apresentou um refinamento conservador das máscaras nas condições avaliadas. Elementos maiores aumentaram a área segmentada, nem sempre reduzindo o número de componentes. A hipótese recebeu suporte parcial, sem comprovação de maior exatidão científica.

## Saídas geradas

O notebook apresenta máscaras intermediárias, comparações morfológicas, contornos sobrepostos, ampliações, tabelas e gráficos de pixels segmentados e componentes conectados. Entre os arquivos salvos estão:

- `entropia_<nome_da_imagem>.csv`
- `figura7_operacoes_morfologicas.png`
- `comparacao_fechamento_kernels.png`
- `comparacao_kernels_fechamento.png`
- `comparacao_ampliada.png`
- `etapas_processamento.png`

## Limitações

O estudo utiliza três imagens e parâmetros selecionados empiricamente. A margem interna pode excluir manchas próximas ao bordo, e a limiarização pode privilegiar a umbra e parte da penumbra. Componentes conectados não equivalem necessariamente a manchas individuais, e a área medida é projetada em pixels, não uma área física solar. A redução de entropia não comprova melhoria da segmentação.

Não foram utilizadas máscaras astronômicas de referência anotadas por especialistas; portanto, não foram calculados precisão, sensibilidade, Dice ou IoU. A verificação computacional realizada durante o desenvolvimento não substitui essa validação científica.

## Referências principais

- Bourgeois et al. (2024). [Sunspots identification through mathematical morphology: the method](https://doi.org/10.1007/s11207-023-02243-1).
- Zhao et al. (2016). [Automatic recognition of sunspots in HSOS full-disk solar images](https://doi.org/10.1017/pasa.2016.17).
- Veeramani e Sudhakar (2024). [Automatic detection of sunspots on solar continuum HMI images blending local–global threshold](https://doi.org/10.1016/j.newast.2023.102089).
- Otsu (1979). [A threshold selection method from gray-level histograms](https://doi.org/10.1109/TSMC.1979.4310076).
- Shannon (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x).
- Bresenham (1965). [Algorithm for computer control of a digital plotter](https://doi.org/10.1147/sj.41.0025).

## Autoras

- Letícia Fernandes Moura Cariri
- Marília Milfont Rangel Lima
- Olga Pedrosa de Sousa

Universidade Estadual do Ceará (UECE) — Fortaleza, Ceará, Brasil.
