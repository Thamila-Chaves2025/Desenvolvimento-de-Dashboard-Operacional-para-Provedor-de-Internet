import pandas as pd
import random
from faker import Faker

fake = Faker("pt_BR")

cidades = ["Vitoria da Conquista","Jequié","Brumado","Itapetinga","Guanambi"]
 # coordenadas aproximadas das cidades
coordenadas = {
    "Vitoria da Conquista": (-14.8619, -40.8442),
    "Jequié": (-13.8575, -40.0836),
    "Brumado": (-14.2036, -41.6653),
    "Itapetinga": (-15.2489, -40.2475),
    "Guanambi": (-14.2231, -42.7814)
}

fake = Faker("pt_BR")

cidades = ["Vitoria da Conquista","Jequié","Brumado","Itapetinga","Guanambi"]

coordenadas = {
    "Vitoria da Conquista": (-14.8619, -40.8442),
    "Jequié": (-13.8575, -40.0836),
    "Brumado": (-14.2036, -41.6653),
    "Itapetinga": (-15.2489, -40.2475),
    "Guanambi": (-14.2231, -42.7814)
}

#  TECNICOS
# Código	               O que faz
#  append()	             adiciona um item na lista
# i	                     contador do loop
# i+1	                  gera ID começando em 1

tecnicos = []

for i in range(10):
    tecnicos.append({
        "id": i+1,
        "nome": fake.first_name(),
        "cidade": random.choice(cidades)
    })

df_tecnicos = pd.DataFrame(tecnicos)



#  CLIENTES


planos = ["200MB","300MB","400MB","500MB","600MB"]

clientes = []

for i in range(100):
    clientes.append({
        "id": i+1,
        "nome": fake.name(),
        "cidade": random.choice(cidades),
        "plano": random.choice(planos),
        "status": random.choice(["Ativo","Ativo","Ativo","Cancelado"])
    })

df_clientes = pd.DataFrame(clientes)


#  ORDENS


tipos = ["Instalação","Suporte","Manutenção"]
status = ["Concluido","Concluido","Concluido","Aberto"]

ordens = []

for i in range(300):

    cliente = df_clientes.sample(1).iloc[0]
    tecnico = df_tecnicos.sample(1).iloc[0]

    cidade = cliente["cidade"]

    lat_base, lon_base = coordenadas[cidade]

    latitude = lat_base + random.uniform(-0.02, 0.02)
    longitude = lon_base + random.uniform(-0.02, 0.02)
    ordens.append({
        "id": i+1,
        "cliente": cliente["nome"],
        "tecnico": tecnico["nome"],
        "tipo": random.choice(tipos),
        "status": random.choice(status),
        "cidade": cliente["cidade"],
        "tempo_atendimento": random.randint(1,5),
        "latitude": latitude,
        "longitude": longitude
    })

df_ordens = pd.DataFrame(ordens)
cidade = cliente["cidade"]

lat_base, lon_base = coordenadas[cidade]

latitude = lat_base + random.uniform(-0.02,0.02)
longitude = lon_base + random.uniform(-0.02,0.02)

# salvar

df_tecnicos.to_csv("data/tecnicos.csv",index=False)
df_clientes.to_csv("data/clientes.csv",index=False)
df_ordens.to_csv("data/ordens_servico.csv",index=False)

print("Dados gerados com sucesso.")