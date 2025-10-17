'''
O Universal Sentence Encoder é um modelo pré-treinado usando um codificador de rede de média profunda (DAN) que codifica frases ou textos inteiros em vetores de números reais. Esses vetores podem ser usados para agrupamento, similaridade de frases, classificação de texto e outras tarefas de Processamento de Linguagem Natural (PLN). 

Fontes:
- Geeks for Geeks - https://www.geeksforgeeks.org/python/word-embedding-using-universal-sentence-encoder-in-python/
- Kaggler - https://www.kaggle.com/models/google/universal-sentence-encoder
- Medium - https://medium.com/@EleventhHourEnthusiast/universal-sentence-encoder-cb240685e596

* Este módulo tem cerca de 1 GB. Dependendo da velocidade da sua rede, pode demorar um pouco para carregar na primeira vez que você executar a inferência com ele.

Bibliotecas Necessárias
- Tensoflow (pip install "tensorflow>=2.0.0" e pip install --upgrade tensorflow-hub)
'''

import tensorflow_hub as hub

# Load pre-trained universal sentence encoder model
embed = hub.load("https://www.kaggle.com/models/google/universal-sentence-encoder/tensorFlow2/universal-sentence-encoder/2")

# Sentences for which you want to create embeddings,
# passed as an array in embed()
Sentences = [
    "How old are you",
    "What is your age",
    "I love to watch Television",
    "I am wearing a wrist watch"
]
embeddings = embed(Sentences)

# Printing embeddings of each sentence
print(embeddings)

# To print each embeddings along with its corresponding 
# sentence below code can be used.
for i in range(len(Sentences)):
    print(Sentences[i])
    print(embeddings[i])