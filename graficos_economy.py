import seaborn as sns
import matplotlib.pyplot as plt

def imprimir_precos(df):
    air_asia = df[df['airline'] == 'AirAsia']
    class_economica_air_asia = air_asia[air_asia['class'] == 'Economy']
    preco_air_asia = class_economica_air_asia['price']

    air_india = df[df['airline'] == 'Air_India']
    class_economica_air_india = air_india[air_india['class'] == 'Economy']
    preco_air_india = class_economica_air_india['price']

    go_first = df[df['airline'] == 'GO_FIRST']
    class_economica_go_first = go_first[go_first['class'] == 'Economy']
    preco_go_first = class_economica_go_first['price']

    indigo = df[df['airline'] == 'Indigo']
    class_economica_indigo = indigo[indigo['class'] == 'Economy']
    preco_indigo = class_economica_indigo['price']

    spicejet = df[df['airline'] == 'SpiceJet']
    class_economica_spicejet = spicejet[spicejet['class'] == 'Economy']
    preco_spicejet = class_economica_spicejet['price']

    vistara = df[df['airline'] == 'Vistara']
    class_economica_vistara = vistara[vistara['class'] == 'Economy']
    preco_vistara = class_economica_vistara['price']

    plt.figure(figsize=(20,10))
    
    plt.subplot(6,1,1)
    sns.histplot(preco_air_asia)

    plt.subplot(6,1,2)
    sns.histplot(preco_air_india)

    plt.subplot(6,1,3)
    sns.histplot(preco_go_first)

    plt.subplot(6,1,4)
    sns.histplot(preco_indigo)

    plt.subplot(6,1,5)
    sns.histplot(preco_spicejet)

    plt.subplot(6,1,6)
    sns.histplot(preco_vistara)

    plt.show()


def imprimir_boxplot(df):
    
    air_asia = df[df['airline'] == 'AirAsia']
    class_economica_air_asia = air_asia[air_asia['class'] == 'Economy']
    preco_air_asia = class_economica_air_asia['price']

    air_india = df[df['airline'] == 'Air_India']
    class_economica_air_india = air_india[air_india['class'] == 'Economy']
    preco_air_india = class_economica_air_india['price']

    go_first = df[df['airline'] == 'GO_FIRST']
    class_economica_go_first = go_first[go_first['class'] == 'Economy']
    preco_go_first = class_economica_go_first['price']

    indigo = df[df['airline'] == 'Indigo']
    class_economica_indigo = indigo[indigo['class'] == 'Economy']
    preco_indigo = class_economica_indigo['price']

    spicejet = df[df['airline'] == 'SpiceJet']
    class_economica_spicejet = spicejet[spicejet['class'] == 'Economy']
    preco_spicejet = class_economica_spicejet['price']

    vistara = df[df['airline'] == 'Vistara']
    class_economica_vistara = vistara[vistara['class'] == 'Economy']
    preco_vistara = class_economica_vistara['price']

    plt.figure(figsize=(8,15))
    
    plt.subplot(6,2,1)
    sns.boxplot(preco_air_asia, color="#B4CDE6")

    plt.subplot(6,2,2)
    sns.boxplot(preco_air_india, color="#B4CDE6")

    plt.subplot(6,2,3)
    sns.boxplot(preco_go_first, color="#B4CDE6")

    plt.subplot(6,2,4)
    sns.boxplot(preco_indigo, color="#B4CDE6")

    plt.subplot(6,2,5)
    sns.boxplot(preco_spicejet, color="#B4CDE6")

    plt.subplot(6,2,6)
    sns.boxplot(preco_vistara, color="#B4CDE6")

    plt.show()


def imprimir_periodos(df):
    bangalore = df[df['source_city'] == 'Bangalore']
    chenai = df[df['source_city'] == 'Chennai']
    delhi = df[df['source_city'] == 'Delhi']
    hyderabad = df[df['source_city'] == 'Hyderabad']
    kolkata = df[df['source_city'] == 'Kolkata']
    mumbai = df[df['source_city'] == 'Mumbai']
    
    plt.figure(figsize=(25,12))

    plt.subplot(2,3,1)
    plt.title('Aéro Porto de Bangalore')
    sns.countplot(data=bangalore, x='departure_time', hue='departure_time')

    plt.subplot(2,3,2)
    plt.title('Aéro Porto de Chennai')
    sns.countplot(data=chenai, x='departure_time', hue='departure_time')

    plt.subplot(2,3,3)
    plt.title('Aéro Porto de Delhi')
    sns.countplot(data=delhi, x='departure_time', hue='departure_time')

    plt.subplot(2,3,4)
    plt.title('Aéro Porto de Hyderabad')
    sns.countplot(data=hyderabad, x='departure_time', hue='departure_time')

    plt.subplot(2,3,5)
    plt.title('Aéro Porto de kolkata')
    sns.countplot(data=kolkata, x='departure_time', hue='departure_time')

    plt.subplot(2,3,6)
    plt.title('Aéro Porto de Mumbai')
    sns.countplot(data=mumbai, x='departure_time', hue='departure_time')

    plt.show()

def imprimir_paradas_economy(df):
    df_economy = df[df['class'] == 'Economy']
    
    ax = sns.countplot(data=df_economy, x='stops', hue='stops', stat='percent')
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()


def imprimir_aeroportos_embarque(df):
    df_business = df[df['class'] == 'Economy']

    plt.title('Taxa de embarque por cidade')
    ax = sns.countplot(data=df_business, x='source_city', hue='source_city', stat='percent')
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()


def imprimir_aeroportos_desembarque(df):
    df_economy = df[df['class'] == 'Economy']
    
    plt.title('Taxa de desembarque por cidade')
    ax = sns.countplot(data=df_economy, x='destination_city', hue='destination_city', stat='percent')
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()




