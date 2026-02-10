# Classificação de Avaliações com LLM (Groq)

O projeto utiliza Python e um modelo LLM da Groq (Llama 3) para analisar avaliações em texto, classificando-as como Positiva, Negativa ou Neutra, além de categorizar automaticamente os feedbacks positivos e negativos.

***Funcionalidades***
- Leitura de avaliações a partir de um arquivo CSV
- Classificação de sentimento usando LLM
- Separação de avaliações positivas e negativas
- Categorização automática:
  - Avaliações negativas: Defeito, Velocidade, Durabilidade, Compatibilidade, Propaganda
  - Avaliações positivas: Qualidade, CustoBenefício, Desempenho, Entrega, Satisfação
- Geração de arquivos CSV para análise posterior

***Tecnologias Utilizadas***

- Python
- Pandas
- Groq API
- Llama 3.1
