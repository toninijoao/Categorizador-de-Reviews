import pandas as pd
import os 
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open('reviews.csv', 'r', encoding='utf-8') as f:
    avaliacoes = [linha.strip() for linha in f.readlines()]

avaliacoes_llm = []

for i, avaliacao in enumerate(avaliacoes, 1):
    print(f"\nAvaliação {i}: {avaliacao}")

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages= [
            {"role": "system", "content": "Você é um analista de dados. Analise a avaliação e classifique-a como 'Positiva', 'Negativa' ou 'Neutra', apenas. De a resposta apenas com a palavra Positiva/Negativa/Neutra, sem pontos nem outras palavras."},
            {"role": "user", "content": avaliacao}
        ],
        temperature=0.3
    )

    avaliacao_llm = completion.choices[0].message.content
    avaliacoes_llm.append(avaliacao_llm)
    

print("\n---RESUMINDO AS AVALIAÇÕES---\n")

dataframe = pd.DataFrame({
    "Avaliação: ": avaliacoes,
    "Classificação: ": avaliacoes_llm, 
})

dataframe.to_csv("resultados_avaliacoes.csv", index = False, encoding="utf-8")

dataframe_lido = pd.read_csv("resultados_avaliacoes.csv")
print(dataframe_lido)

avaliacoes_negativas = dataframe[dataframe["Classificação: "] == "Negativa"]
avaliacoes_negativas.to_csv("avaliacoes_negativas.csv", index=False, encoding="utf-8")

avaliacoes_positivas = dataframe[dataframe["Classificação: "] == "Positiva"]
avaliacoes_positivas.to_csv("avaliacoes_positivas.csv", index=False, encoding="utf-8")

total_avaliacoes = len(dataframe)
total_negativas = len(avaliacoes_negativas)
total_positivas = len(avaliacoes_positivas)

print(f"\n\n---AVALIAÇÕES NEGATIVAS ({total_negativas})---\n")

pd.DataFrame( columns=["Nº Avaliação", "Categoria"] ).to_csv( "resultados_categorias_negativas.csv", index=False, encoding="utf-8" )

for idx, avaliacao in avaliacoes_negativas["Avaliação: "].items():

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", 
            "content": (
            "Você é um classificador. Classifique a avaliação negativa em UMA palavra apenas, "
            "escolhendo uma entre estas categorias fixas: "
            "Defeito, Velocidade, Durabilidade, Compatibilidade, Propaganda. "
            "Responda SOMENTE com a palavra da categoria, sem explicações.")
            },
            {"role": "user", "content": avaliacao}
        ],
        temperature=0.3
    )

    categoria_llm = completion.choices[0].message.content.strip()

    linha = pd.DataFrame({
        "Nº Avaliação": [idx],
        "Categoria": [categoria_llm]
    })

    linha.to_csv("resultados_categorias_negativas.csv", 
                 mode="a", 
                 header=False, 
                 index=False, 
                 encoding="utf-8"
                 )

resultado_categorias = pd.read_csv("resultados_categorias_negativas.csv")
print(resultado_categorias)

print(f"\n\n---AVALIAÇÕES POSITIVAS({total_positivas})---\n")

pd.DataFrame(
    columns=["Nº Avaliação", "Categoria"]
).to_csv(
    "resultados_categorias_positivas.csv",
    index=False,
    encoding="utf-8"
)

for idx, avaliacao in avaliacoes_positivas["Avaliação: "].items():
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", 
             "content": (
                "Você é um classificador. Classifique a avaliação positiva em apenas UMA palavra."
                "escolhendo uma entre estas categorias fixas: "
                "Qualidade, CustoBenefício, Desempenho, Entrega, Satisfação."
                "Responda SOMENTE com a palavra da categoria, sem explicações."
            )},
            {"role": "user", "content": avaliacao}
        ],
        temperature=0.3
    )

    categoria_llm = completion.choices[0].message.content.strip()

    linha = pd.DataFrame({
        "Nº Avaliação": [idx],
        "Categoria": [categoria_llm]
    })

    linha.to_csv(
        "resultados_categorias_positivas.csv",
        mode="a",
        header=False,
        index=False,
        encoding="utf-8"
    )

resultado_categorias_positivas = pd.read_csv("resultados_categorias_positivas.csv")
print(resultado_categorias_positivas)