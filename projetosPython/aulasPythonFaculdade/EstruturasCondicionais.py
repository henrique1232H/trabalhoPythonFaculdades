print("Bem-vindo à Maquina de Venda Automatica de Ingressos de cinema");

age = int(input("Digite sua idade: "))

if age <= 12: 
    print("Assista o filme infantil")
elif 12 <= age < 18: 
    print("Assista esse filme")
else:
    print("Assista o filme adulto")