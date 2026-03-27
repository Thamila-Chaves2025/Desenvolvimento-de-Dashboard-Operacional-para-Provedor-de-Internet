import pandas as pd

def produtividade_tecnicos(ordens):

    concluido = ordens[ordens["status"]=="Concluido"]

    ranking = concluido["tecnico"].value_counts().reset_index()

    ranking.columns = ["tecnico","atendimentos"]

    return ranking


def detectar_baixa_produtividade(ordens):

    ranking = produtividade_tecnicos(ordens)

    media = ranking["atendimentos"].mean()

    baixa = ranking[ranking["atendimentos"] < media]

    return baixa