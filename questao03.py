import pandas as pd

arquivo = 'pessoas.csv'
df = pd.read_csv(arquivo)
print(df.head())

def carregar_pessoas_csv(arquivo: str):
    df = pd.read_csv(arquivo)
    return df.to_dict(orient="records")

pessoas_do_csv = carregar_pessoas_csv("pessoas.csv")


print(pessoas_do_csv)
from questao02 import resultado

def exportar_csv(pessoas: list, nome_arquivo: str):
    df = pd.DataFrame(pessoas)
    
    df.to_csv(nome_arquivo, index=False, encoding="utf-8")
    print(f"Arquivo '{nome_arquivo}' exportado com sucesso!")

exportar_csv(resultado, "pessoas_lista.csv")