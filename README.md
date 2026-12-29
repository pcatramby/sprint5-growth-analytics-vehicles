# Radar de anúncios de veículos — Growth Analytics

Protótipo didático assistido por IA, para revisão e personalização pelo estudante. **Dados inteiramente sintéticos** (240 anúncios de veículos, cenário de marketing em Portugal). Não contém dados de clientes e não comprova experiência, autoria independente, aprendizagem validada ou resultados comerciais reais.

## Objetivo
Explorar a distribuição de preços e a relação entre quilometragem e preço, e comparar aquisição de leads por canal. Aplicação Streamlit com filtros, histograma, dispersão, caixas de seleção e indicadores de clique, lead e custo.

O arquivo `vehicles_us.csv` mantém o nome indicado na estrutura de referência do projeto, mas contém dados fictícios gerados localmente por `generate_data.py`.

## Executar
```bash
python -m venv .venv
# Ative o ambiente virtual conforme seu sistema operacional.
python -m pip install -r requirements.txt
streamlit run app.py
```
Abra a URL informada no terminal (por padrão a porta é 10000, definida em .streamlit/config.toml).

## Publicar no Render
Crie um repositório GitHub com os arquivos desta pasta, depois um serviço Web Python com:
- Build Command: `pip install -r requirements.txt`
- Start Command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`
- Plano gratuito, se disponível.

**Aplicação publicada:** [Acessar o dashboard no Render](https://sprint5-growth-analytics-vehicles.onrender.com). Deploy gratuito confirmado em 29/12/2026, com teste online do filtro Pesquisa (78 anúncios, 1.401 leads, CPL €10,66 e conversão 8,56%) e da ocultação do histograma. O plano gratuito pode apresentar atraso na primeira abertura após inatividade.

## Notebook
Abra `notebooks/EDA.ipynb` no Jupyter ou VS Code. A base é localizada a partir da raiz ou da pasta notebooks. Execute as células em ordem.

## Testes
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```
Os três testes automatizados passaram localmente. As quatro células do notebook foram verificadas em execução Python sequencial; o kernel interativo não pôde ser validado no ambiente de teste.

## Resultados fictícios
240 anúncios; 2.912 leads; €30.153,90 de investimento; CPL de €10,36; conversão clique → lead de 7,14%. São valores derivados da simulação, sem significado de desempenho real.

## Revisão pessoal antes de qualquer entrega acadêmica
- Ler e reproduzir a análise; confirmar como são calculados CPL, CTR e conversão.
- Alterar um filtro, uma visualização e algum aspecto do código, explicando o motivo.
- Confirmar regras acadêmicas sobre assistência de IA e atribuição.
- Revisar e reproduzir os resultados do [aplicativo publicado](https://sprint5-growth-analytics-vehicles.onrender.com).
- Fazer a entrega pessoalmente caso exigido pelo curso e responder às revisões.
