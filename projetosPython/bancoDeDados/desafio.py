import sqlite3
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def createTable():

    conn = sqlite3.connect("dados_vendas.db");
    cursor = conn.cursor();

    create_table = """
    CREATE TABLE IF NOT EXISTS vendas1 (
        id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
        data_venda DATE,
        produto TEXT NOT NULL,
        categoria TEXT NOT NULL,
        valor_venda REAL
    )
    """

    cursor.execute(create_table)

    # cursor.execute('''
    # INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
    # ('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
    # ('2023-01-05', 'Produto B', 'Roupas', 350.00),
    # ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
    # ('2023-03-15', 'Produto D', 'Livros', 200.00),
    # ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
    # ('2023-04-02', 'Produto F', 'Roupas', 400.00),
    # ('2023-05-05', 'Produto G', 'Livros', 150.00),
    # ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
    # ('2023-07-20', 'Produto I', 'Roupas', 600.00),
    # ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
    # ('2023-09-30', 'Produto K', 'Livros', 300.00),
    # ('2023-10-05', 'Produto L', 'Roupas', 450.00),
    # ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
    # ('2023-12-20', 'Produto N', 'Livros', 250.00);
    # ''')

    return [cursor, conn]

(cursor, conn) = createTable();

def createLogic():

    # Aqui vamos buscar os dados do banco de dados
    cursor.execute("SELECT * FROM vendas1");

    products = cursor.fetchall();


    # Aqui vamos transformar os dados em um DataFrame do pandas para facilitar a análise
    transformInArray = []

    for product in products:
        betterProduct = {"name": product[2], "categoria": product[3], "valor": product[4]}
        transformInArray.append(betterProduct)

    df_product = pd.DataFrame(transformInArray)


    # Agora vamos fazer algumas análises básicas
    valueProduct = df_product["categoria"].value_counts();
    earningProduct = df_product.groupby("categoria")["valor"].sum();
    mediaProduct = df_product.groupby("categoria")["valor"].mean();



    # Agora vamos agrupar todos os produtos por categoria
    allProductEletric = df_product[df_product["categoria"] == "Eletrônicos"];
    allProductClothes = df_product[df_product["categoria"] == "Roupas"];
    allProductBooks = df_product[df_product["categoria"] == "Livros"];

    maxValueEletric = allProductEletric["valor"].max();
    maxValueClothes = allProductClothes["valor"].max();
    maxValueBook = allProductBooks["valor"].max();


    # Agora vamos criar os gráficos

    # Vamos criar os labels para os gráficos
    productCategory = df_product["categoria"].unique()
    
    # Configuração do estilo dos gráficos
    fig, axes = plt.subplots(nrows=4, ncols=2, figsize=(18, 18))

    # Achatar a matriz de eixos para facilitar o acesso
    axes = axes.flatten()


    axes[0].set_title("Categoria mais vendida:");
    sns.barplot(x=productCategory, y=[valueProduct["Eletrônicos"], valueProduct["Roupas"], valueProduct["Livros"]], ax=axes[0], color="red")
    
    axes[1].set_title("Gasto Médio por Área (Porcentagem):")
    axes[1].pie([mediaProduct["Eletrônicos"], mediaProduct["Roupas"], mediaProduct["Livros"]], labels=productCategory, autopct="%1.1f%%")

    axes[2].set_title("Ganho Total Por Área:")
    axes[2].barh(productCategory, [earningProduct["Eletrônicos"], earningProduct["Roupas"], earningProduct["Livros"]])

    axes[3].set_title("Produto e seu Preço na Categoria de Eletronicos:")
    sns.barplot(x=allProductEletric["name"], y=allProductEletric["valor"], ax=axes[3], color="orange")

    axes[4].set_title("Produto Mais caro por Categoria")
    axes[4].barh(productCategory, [maxValueBook, maxValueClothes, maxValueEletric])

    axes[5].set_title("Produto e seu Preço na Categoria de Roupas:")
    sns.barplot(x=allProductClothes["name"], y=allProductClothes["valor"], ax=axes[5], color="green")

    axes[6].set_title("Produto e seu Preço na Categoria de Livros:");
    axes[6].barh(allProductBooks["name"], allProductBooks["valor"])

    # Desativar o oitavo gráfico (não utilizado)
    axes[7].axis("off")

    # Ajuste de layout para evitar sobreposição

    plt.subplots_adjust(
    left=0.1,   # Margem esquerda
    right=0.9,  # Margem direita
    top=0.9,    # Margem superior
    bottom=0.1, # Margem inferior
    hspace=0.4, # Espaçamento vertical entre os gráficos
    wspace=0.3  # Espaçamento horizontal entre os gráficos
)
    # Exibir os gráficos
    plt.show()




createLogic()




conn.commit()
conn.close()