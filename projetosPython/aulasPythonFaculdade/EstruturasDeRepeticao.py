numbers = [1,2,3,4,5];

# for number in numbers:
#     print(number)

number = int(input("Digite um número:"))

while number != 0:
    if number % 2 == 0:
        print("O número é par")
    else:
        print("O número é impar")
    number = int(input("Digite um número ou aperte 0 pra sair:"))