#Questao 02
import pandas as pd
import ast

def carregar_csv_completo(pessoas_arquivo: str, gostos_arquivo: str):
    
    df_pessoas = pd.read_csv(pessoas_arquivo)
    df_gostos = pd.read_csv(gostos_arquivo)


    if "gostos" in df_pessoas.columns:
        df_pessoas["gostos"] = df_pessoas["gostos"].apply(
            lambda x: ast.literal_eval(x) if isinstance(x, str) else x
        )


    df_resultado = pd.merge(df_pessoas, df_gostos, on="id", how="left")


    if "gostos_x" in df_resultado.columns and "gostos_y" in df_resultado.columns:
        df_resultado["gostos"] = df_resultado.apply(
            lambda row: list(set((row["gostos_x"] or []) + (row["gostos_y"] or []))), axis=1
        )
        df_resultado.drop(columns=["gostos_x", "gostos_y"], inplace=True)

    resultado = df_resultado.to_dict(orient="records")
    return resultado


resultado_final = carregar_csv_completo("pessoas.csv", "gostos.csv")


for pessoa in resultado_final:
    print(pessoa)



from questao01 import criar_pessoas

def adicionar_gostos(pessoas: list, gostos: list):
    gostos_dict = {g["id"]: g["gostos"] for g in gostos}
    resultado = []
    for pessoa in pessoas:
        pessoa["gostos"] = gostos_dict.get(pessoa["id"], [])
        resultado.append(pessoa)
    return resultado

pessoas = [
    criar_pessoas("André", 30, 1),
    criar_pessoas("Carlos", 25, 2),
    criar_pessoas("Felipe", 20, 3),
    criar_pessoas("Lucas", 28, 4),
    criar_pessoas("Marcos", 22, 5),
]

gostos = [
    {"id": 1, "gostos": ['Moda', 'Ciência']},
    {"id": 2, "gostos": ['História', 'Games', 'Viagem']},
    {"id": 3, "gostos": ['Cinema', 'Natureza']},
    {"id": 4, "gostos": ['Natureza', 'Futebol']},
    {"id": 5, "gostos": ['Política', 'Dança', 'Viagem', 'Natureza']},
]


resultado = adicionar_gostos(pessoas, gostos)
print(resultado)