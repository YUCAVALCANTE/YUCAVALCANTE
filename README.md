<h1 align="center">Yury Cavalcante</h1>
<p align="center">
  <b>Data Science · Machine Learning · Deep Learning · Visão Computacional · LLMs</b><br>
  Mestre em Gestão de Projetos · Especialista em Data Science e Business Intelligence
</p>

<p align="center">
  <a href="https://yucavalcante.com"><img src="https://img.shields.io/badge/Portf%C3%B3lio-yucavalcante.com-16181b?style=flat"></a>
  <a href="https://www.linkedin.com/in/yucavalcante/"><img src="https://img.shields.io/badge/LinkedIn-yucavalcante-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>

---

### Sobre mim

Trabalho na interseção entre **gestão e ciência de dados**: transformar dados públicos e de negócio em modelos que respondem perguntas reais — com avaliação rigorosa, explicabilidade e código pronto para produção.

Escrevo a série **IA sem mágica** no [Medium](https://medium.com/@yucavalcante) e sobre ML, visualização e previsão no [LinkedIn](https://www.linkedin.com/in/yucavalcante/). Todo artigo tem o código aberto aqui, e os projetos mais recentes rodam direto no navegador.

### Projetos em destaque

> Cada projeto é ponta a ponta, com dados reais, avaliação séria e README em formato de relatório. O último, sem link, está em construção.

| Projeto | Área | Destaques |
|---|---|---|
| [**Atrasos de voos no Brasil**](https://github.com/YUCAVALCANTE/atrasos-voos-brasil) · [dashboard](https://yucavalcante.com/voos/) | Machine Learning | 2,5 mi de voos da ANAC · validação temporal · LightGBM vs. baselines (AUC 0,73) · SHAP · MLflow · API FastAPI · Docker · CI |
| [**Como uma IA enxerga um jogo e decide onde clicar**](https://github.com/YUCAVALCANTE/agente-revoada) · [demo](https://yucavalcante.com/agente-revoada/) | Visão computacional | Jogo original como gerador de dados rotulados · YOLOv8 COCO vs. treinado no jogo (o COCO chama as aves de "kite") · políticas de mira sob latência · ONNX no navegador com Web Worker · testes e CI |
| [**Carros que ninguém projetou: algoritmos genéticos**](https://github.com/YUCAVALCANTE/algoritmos-geneticos) · [demo](https://yucavalcante.com/algoritmos-geneticos/) | Otimização / Algoritmos genéticos | Carros 2D evoluindo ao vivo no navegador · física determinística (mesmo resultado no Node e no navegador) · aptidão mal formulada (reward hacking) · diversidade e elitismo · generalização para pistas novas · AG vs. busca aleatória e hill climbing · testes e CI |
| [**LLMs não pensam em palavras**](https://github.com/YUCAVALCANTE/llm-por-dentro) · [demo](https://yucavalcante.com/llm-por-dentro/) | Modelos de linguagem / NLP | GPT-2 português rodando no navegador (Transformers.js + ONNX) · tokens, vetores, atenção e próximo token ao vivo · sentidos de "banco" camada a camada · custo em tokens PT × EN · atenção × atribuição · testes e CI |
| [**RAG na prática: com e sem RAG**](https://github.com/YUCAVALCANTE/rag-na-pratica) · [demo](https://yucavalcante.com/rag-na-pratica/) | LLMs / RAG | Mesmo modelo com e sem RAG em 176 perguntas (SQuAD, Kaggle): acerto de 7% para 58% · BM25 × embeddings × híbrida + reranker (recall@3 de 93%) · portão de relevância (recusa correta fora da base de 12% para 92%) · quando não usar RAG (contagem: 0% × 100%) · testes e CI |
| [**Comércio exterior brasileiro até 2030**](https://github.com/YUCAVALCANTE/comercio-exterior-brasileiro) · [painel](https://yucavalcante.com/comercio-exterior-brasileiro/) · [aeroportos](https://yucavalcante.com/comercio-exterior-brasileiro/?visao=aeroportos) | Séries temporais e Engenharia de Dados | Comex Stat desde 1997 · ingênuo sazonal vs. Holt-Winters vs. log-linear em validação temporal · faixas empíricas até 2030 · DuckDB + dbt · Streamlit |
| **Previsão com dados externos** | Deep Learning | PyTorch · LSTM e Transformer temporal vs. modelos clássicos · validação temporal · intervalos de incerteza |

### Open source · em planejamento

[**Project Daedalus**](https://github.com/YUCAVALCANTE/project-daedalus) · [página](https://yucavalcante.com/project-daedalus/): infraestrutura aberta para reconstruir, prever e simular a propagação de atrasos na aviação comercial, com grafos temporais, regras matemáticas de propagação, machine learning (de XGBoost a GNN) e simulação de eventos discretos sobre dados reais do BTS e da ANAC. Proposta, arquitetura, ADRs e roadmap já publicados; desenvolvimento de **jan a jun de 2027**, em 9 releases com critério de aceite.

[**Project Veritas**](https://github.com/YUCAVALCANTE/project-veritas) · [página](https://yucavalcante.com/project-veritas/): infraestrutura aberta para rastrear como retratações e correções se propagam pela literatura científica, com grafo temporal de evidências, NLP de contextos de citação, fila de revisão auditável e RAG verificável sobre dados reais (Retraction Watch, OpenAlex, Europe PMC). Desenvolvimento de **jul a dez de 2027**, depois do Daedalus.

[**Project Horizon**](https://github.com/YUCAVALCANTE/project-horizon) · [página](https://yucavalcante.com/project-horizon/): infraestrutura aberta para modelar barreiras nas calçadas e calcular rotas a pé adaptadas a cada pessoa, com grafo pedonal, fusão de evidências com incerteza explícita e roteamento multicritério sobre dados reais (Project Sidewalk, OpenStreetMap, GeoSampa), começando por São Paulo. Desenvolvimento de **jan a jun de 2028**, depois do Veritas.

[**Project Argus**](https://github.com/YUCAVALCANTE/project-argus) · [página](https://yucavalcante.com/project-argus/): infraestrutura aberta para analisar compras públicas com dados oficiais (PNCP, Compras.gov.br), com resolução de entidades, matching semântico de itens comparáveis, preço de referência com estatística robusta e pacotes de evidência para revisão humana, sem acusar ninguém por algoritmo. Desenvolvimento de **jul a dez de 2028**, depois do Horizon.

[**Project Gaia**](https://github.com/YUCAVALCANTE/project-gaia) · [página](https://yucavalcante.com/project-gaia/): infraestrutura aberta para antecipar cheias em bacias brasileiras, com fusão de dados de chuva e vazão, topologia fluvial, modelos hidrológicos híbridos (LSTM, MC-LSTM) e previsão probabilística sobre dados reais (CAMELS-BR, ANA, Cemaden). Desenvolvimento de **jan a jun de 2029**, depois do Argus.

[**Open Data Engineering Toolkit**](https://github.com/YUCAVALCANTE/open-data-engineering-toolkit): dez pacotes Python pequenos e independentes para problemas reais de dados, um a cada uma ou duas semanas de dez/2026 a abr/2027, cada um com repositório, testes e publicação próprios no PyPI. O primeiro, [`ode-alfa`](https://github.com/YUCAVALCANTE/ode-alfa), valida CPF e CNPJ (inclusive o alfanumérico) offline, em lote (CSV e Parquet), com scanner de código e auditoria de migração, e já está no [PyPI](https://pypi.org/project/ode-alfa/) (v0.3.0).

[**Technology for Human Autonomy**](https://github.com/YUCAVALCANTE/technology-for-human-autonomy): dez projetos open source para ampliar autonomia e acesso a serviços, entre cinco pacotes (gráficos e documentos acessíveis, linguagem simples, proteção de dados pessoais, segurança do consumidor) e cinco plataformas (direitos, medicamentos, carreira, conhecimento offline e análise de dados assistiva). Execução local, privacidade por padrão e teste com pessoas; pacotes de abr a mai/2027 e plataformas de jun/2027 a jul/2028.

### Estudos e artigos

- [**Case_Study**](https://github.com/YUCAVALCANTE/Case_Study) — receita de bagagem extra com Pandas e ML; comparação SHAP vs. LIME
- [**ML_Studies**](https://github.com/YUCAVALCANTE/ML_Studies) — fundamentos de ML: árvores, SVM, KNN, PCA, clusterização, detecção de anomalias, viés-variância
- [**Tutorials_Linkedin**](https://github.com/YUCAVALCANTE/Tutorials_Linkedin) — código dos artigos: *Previsão Não É Magia*, árvores de decisão do zero com Polars, previsão de atrasos de voos
- [**DATAVIZ_MATPLOTLIB**](https://github.com/YUCAVALCANTE/DATAVIZ_MATPLOTLIB) — *Matplotlib em Foco: A Arte da Visualização de Dados com Python*

### Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Polars](https://img.shields.io/badge/Polars-CD792C?style=flat&logo=polars&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat&logo=huggingface&logoColor=black)
![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat&logo=onnx&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=flat&logo=mlflow&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat&logo=duckdb&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat&logo=powerbi&logoColor=black)
