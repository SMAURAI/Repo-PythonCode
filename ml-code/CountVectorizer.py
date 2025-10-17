'''
Countvectorizer é um método para converter texto em dados numéricos, facilitando seu uso direto em modelos de aprendizado de máquina e aprendizado profundo, como classificação de texto. Por padrão, ele converte o texto para minúsculas e usa a tokenização em nível de palavra.

Fontes
Medium - https://towardsdatascience.com/basics-of-countvectorizer-e26677900f9c/
IBM - https://www.ibm.com/reference/python/countvectorizer
Artigo - Music Recommendation System Using Multiple Machine Learning Models (Tyagi et al, 2023) - https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4638629

Uso: Extração de características

Bibliotecas Necessárias
- Pandas - para visualizar a matriz
- Sklearn (pip install scikit-learn) - para realizar a vetorização
'''
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

# Importação de CSV
#dados = pd.read_csv("~/Documentos/Código/SMSSpamCollection.csv")
#dados.head()

text = ['Hello my name is james',
'james this is my python notebook',
'james trying to create a big dataset',
'james of words to try differnt',
'features of count vectorizer']

coun_vect = CountVectorizer()
#coun_vect = CountVectorizer(lowercase=False) # versão que não converte para minuscula
#coun_vect = CountVectorizer(stop_words= ['is','to','my']) # definição de stopwords em lista
#coun_vect = CountVectorizer(stop_words='english') # incorporação da stopwords do sklearn
#coun_vect = CountVectorizer(max_df=1) # ignora palavras que ocorrem acima da frequência (valores absolutos)
#coun_vect = CountVectorizer(max_df=0.75) # ignora palavras que ocorrem acima da frequência / porcentagem
#coun_vect = CountVectorizer(min_df=2) # ignora palavras que ocorrem abaixo da frequência (valores absolutos)
#coun_vect = CountVectorizer(max_features=3) # TOP X palavras mais ocorrentes nos dados

count_matrix = coun_vect.fit_transform(text)
# Uso de Matriz Importada CSV
#matrix = coun_vect.fit_transform(dados.text)

#print(coun_vect.vocabulary_) # coleção de palavras na matriz, fornece o índice de cada palavra (!!não retorna a contagem de frequência)

count_array = count_matrix.toarray()

df = pd.DataFrame(data=count_array,columns = coun_vect.get_feature_names_out())

print(df)