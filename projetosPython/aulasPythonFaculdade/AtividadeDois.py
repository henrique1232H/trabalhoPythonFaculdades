
import matplotlib.pyplot as plt

library = [
    {"title": "elric", "author": "michael", "genre": "fantasia", "available_quantity": 5},
    {"title": "Batman o Cavaleiro das Trevas", "author": "Frank Miller", "genre": "Quadrinho", "available_quantity": 5},
    {"title": "O ato e o Fato", "author": "Henrique", "genre": "Historia", "available_quantity": 5},
    {"title": "Assassins Creed", "author": "Louco", "genre": "Ação", "available_quantity": 5},
    {"title": "Amor Proibido", "author": "Louco", "genre": "Ação", "available_quantity": 0},
    ]




def dotted():
    print("----------------------------------------------------------------------------------------------")

print("Bem vindo a biblioteca online!");

def menu():
    print("Veja todas as opções:");
    dotted()
    print("1- Cadastrar novos livros.");
    print("2- Listar todos os livros disponíveis.");
    print("3- Buscar um livro pelo título.");
    print("0- Para fechar o Programa.")
    dotted()

menu()

choose = int(input("Escolha uma opção: "))



while choose != 0:
    if choose == 1:
        print("Preencha os dados sobre esse livros");
        dotted()
        title = input("Título do livro: ");
        author = input("Autor do livro: ");
        genre = input("Gênero do livro: ");
        available_quantity = int(input("Digite a quantidade disponivel:"))
        

        dotted()
        print(f"O livro {title} foi adicionado!")

        library.append({"title": title, "author": author, "genre": genre, "available_quantity": available_quantity })

    if choose == 2:
        if len(library) == 0:
            print("Ainda não temos nenhum livro cadastrado no momento. Cadastre um!");
            dotted();
        else:
            booksAvailable = list(filter(lambda x: x["available_quantity"] != 0, library));

            print("Listando todos os livros disponíveis: ");
            dotted()

            for books in booksAvailable:
                print(f"Título: {books["title"]}")
                print(f"Autor: {books["author"]}")
                print(f"Gênero: {books["genre"]}")
                print(f"Quantidade Disponível: {books["available_quantity"]}")
                dotted()

            count = []
            genreNames = [genre["genre"] for genre in booksAvailable]

            for bookies in genreNames:
                count.append(genreNames.count(bookies))

            plt.title("Gráfico de Livro por Gênero:");
            
            print(genreNames, count)

            plt.bar(genreNames,count);
            plt.show()
            



    if choose == 3:
        titleName = input("Digite o nome do livro: ");
        dotted()

        searchTitle = list(filter(lambda x: x["title"].upper() == titleName.upper(), library));

        if len(searchTitle) == 0:
            print("Não foi encontrado nenhum livro com esse nome. Tente novamente ou cadastre ele");
            dotted()
        elif searchTitle[0]["available_quantity"] == 0:
            print("Infelizmente não temos mais cópias desse livro")
            print("Procure um novo livro.")
            dotted()
        else:
            print("Livros cadastrados com esse nome:")
            dotted()
            
            for books in searchTitle:
                print(f"Título: {books["title"]}")
                print(f"Autor: {books["author"]}")
                print(f"Gênero: {books["genre"]}")
                print(f"Quantidade Disponível: {books["available_quantity"]}")
                dotted()


    menu()

    choose = int(input("Escolha uma opção: "))

    

