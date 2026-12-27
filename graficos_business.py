import seaborn as sns
import matplotlib.pyplot as plt

def imprimir_precos(df):
    
    air_india = df[df['airline'] == 'Air_India']
    class_business_air_india = air_india[air_india['class'] == 'Business']
    preco_air_india = class_business_air_india['price']

    vistara = df[df['airline'] == 'Vistara']
    class_business_vistara = vistara[vistara['class'] == 'Business']
    preco_vistara = class_business_vistara['price']

    
    plt.figure(figsize=(11,7))
    plt.subplot(2,1,1)
    sns.histplot(preco_air_india)
    plt.title('Distribuição de preços')

    plt.subplot(2,1,2)
    sns.histplot(preco_vistara)

    plt.show()

def imprimir_aeroportos_embarque(df):
    df_business = df[df['class'] == 'Business']

    plt.title('Taxa de embarque por cidade')
    ax = sns.countplot(data=df_business, x='source_city', hue='source_city', stat='percent')
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()


def imprimir_periodos(df):
    df_business = df[df['class'] == 'Business']
    bangalore = df_business[df_business['source_city'] == 'Bangalore']
    chenai = df_business[df_business['source_city'] == 'Chennai']
    delhi = df_business[df_business['source_city'] == 'Delhi']
    hyderabad = df_business[df_business['source_city'] == 'Hyderabad']
    kolkata = df_business[df_business['source_city'] == 'Kolkata']
    mumbai = df_business[df_business['source_city'] == 'Mumbai']
    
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

def imprimir_aeroportos_desembarque(df):
    df_business = df[df['class'] == 'Business']
    
    plt.title('Taxa de desembarque por cidade')
    ax = sns.countplot(data=df_business, x='destination_city', hue='destination_city', stat='percent')
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()



def imprimir_airline_business(df):
    df_business = df[df['class'] == 'Business']
    
    plt.title('Taxa de serviço por companhia aérea ')
    cores = {'Air_India': '#AC93CA', 'Vistara': '#C7E8D4'}
    ax = sns.countplot(data=df_business, x='airline', hue='airline', stat='percent', palette=cores)
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()

def imprimir_paradas(df):
    df_business = df[df['class'] == 'Business']
    
    plt.title('Taxa de voos com ou sem paradas')
    cores = {'zero': '#AC93CA', 'one': '#C7E8D4', 'two_or_more': '#C5D4EB'}
    ax = sns.countplot(data=df_business, x='stops', hue='stops', stat='percent', palette=cores)
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%')
    plt.show()

def imprimir_boxplot_preco_vistara(df):
    media_preco_vistara = df[df['airline'] == 'Vistara']
    media_preco_vistara_business = media_preco_vistara[media_preco_vistara['class'] == 'Business']
    sns.boxplot(media_preco_vistara.price, color="#C7E8D4")


def imprimir_boxplot_preco_air_india(df):
    media_preco_air_india = df[df['airline'] == 'Air_India']
    media_preco_air_india_business = media_preco_air_india[media_preco_air_india['class'] == 'Business']
    sns.boxplot(media_preco_air_india_business.price, color="#C7E8D4")

def imprimir_boxplot_precos(df):
    media_preco_vistara = df[df['airline'] == 'Vistara']
    media_preco_vistara_business = media_preco_vistara[media_preco_vistara['class'] == 'Business']

    media_preco_air_india = df[df['airline'] == 'Air_India']
    media_preco_air_india_business = media_preco_air_india[media_preco_air_india['class'] == 'Business']
    
    plt.figure(figsize=(15,7))
    plt.subplot(1,2,1)
    sns.boxplot(media_preco_vistara_business.price, color="#AC93CA")
    plt.title('Mediana de preço da Air India')

    plt.subplot(1,2,2)
    sns.boxplot(media_preco_air_india_business.price, color="#C7E8D4")
    plt.title('Mediana de preço da Vistara')

    
    