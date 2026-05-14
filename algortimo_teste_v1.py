import pandas as pd

# =========================
# LEITURA DOS ARQUIVOS
# =========================

variantes = pd.read_csv("variantes.csv")

doencas = pd.read_csv("doencas.csv")

# =========================
# PADRONIZAÇÃO
# =========================

variantes["gene"] = variantes["gene"].str.upper()
doencas["gene"] = doencas["gene"].str.upper()

variantes["zigosidade"] = variantes["zigosidade"].str.lower()
variantes["sexo"] = variantes["sexo"].str.upper()

doencas["heranca"] = doencas["heranca"].str.lower()

# =========================
# FUNÇÃO DE COMPATIBILIDADE
# =========================

def compativel(zigo, heranca, sexo):

    # dominante autossômica
    if heranca == "dominante":
        return zigo == "het"

    # recessiva autossômica
    elif heranca == "recessiva":
        return zigo == "hom"

    # ligada ao X recessiva
    elif heranca == "ligada_x_recessiva":

        # homem
        if sexo == "M":
            return True

        # mulher homozigota
        elif sexo == "F" and zigo == "hom":
            return True

    # ligada ao X dominante
    elif heranca == "ligada_x_dominante":
        return zigo in ["het", "hom"]

    # ligada ao Y
    elif heranca == "ligada_y":
        return sexo == "M"

    return False

# =========================
# LISTA FINAL
# =========================

resultados = []

# =========================
# VERIFICAÇÃO
# =========================

for _, variante in variantes.iterrows():

    gene_var = variante["gene"]
    zigo = variante["zigosidade"]
    sexo = variante["sexo"]

    # doenças do mesmo gene
    candidatos = doencas[doencas["gene"] == gene_var]

    for _, doenca in candidatos.iterrows():

        heranca = doenca["heranca"]

        if compativel(zigo, heranca, sexo):

            resultados.append({
                "gene": gene_var,
                "zigosidade": zigo,
                "sexo": sexo,
                "doenca": doenca["doenca"],
                "heranca": heranca
            })

# =========================
# SALVAR RESULTADO
# =========================

resultado_final = pd.DataFrame(resultados)

resultado_final.to_csv(
    "variantes_compativeis.csv",
    index=False
)

print(resultado_final)