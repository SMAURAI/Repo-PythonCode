'''
MinMaxScaler é um dos método para transformar características (variáveis) de um conjunto de dados em uma escala comum. Nele, os dados são transformados em um intervalo específico, geralmente entre o intervalo de (0, 1) ou (-1, 1). Ele redimensiona os dados para garantir que o valor mínimo seja mapeado para 0 e o valor máximo seja dimensionado para 1 (ou -1 se estiver usando o intervalo [-1, 1]). Entretanto, é sensível a valores discrepantes, pois eles podem afetar o alcance da escala.

Fontes:
Medium - https://medium.com/@vinodkumargr/07-standardization-and-normalization-techniques-in-machine-learning-standardscaler-3890a89bddbf
Artigo - Music Recommendation System Using Multiple Machine Learning Models (Tyagi et al, 2023) - https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4638629

Aplicação: Processamento de dados (Normalização)

Bibliotecas Necessárias
- Sklearn (pip install scikit-learn) - para normalização dos dados
'''
# import the MinMaxScaler library from sklearn
from sklearn.preprocessing import MinMaxScaler

# load Sample data
data = [[1.0], [2.0], [3.0], [4.0], [5.0]]

# Create a MinMaxScaler instance
min_max_scaler = MinMaxScaler()
# Formula matemática => x_normalized = (x - min(x)) / (max(x) - min(x))

# Fit and Transform the scaler to the data and transform the data
scaled_data = min_max_scaler.fit_transform(data)

# Print the scaled data
print(scaled_data)