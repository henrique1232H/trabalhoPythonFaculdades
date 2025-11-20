print("Bem-Vindo ao sistema de gestão de notas de alunos");
print("Digite 0 se você quer adicionar uma nota.");
print("Digite 1 para sair.");

addTask = int(input("Digite um número: "))


# Para guardar todas as escolhas do úsuario
taskNumber = [];

# Se o úsuario decidir sair 
while addTask == 1:
    break


# Uma função para somar e fazer a média das notas
def sum(task):
    newNote = 0
    checkLenght = len(task);
    for tasks in task:
        newNote = newNote + tasks
    
    calc = newNote / checkLenght;
    return calc

# Uma função para checar se o aluno passou de ano ou não
def checkIfStudentPassed(gradeAverage):

    # Aqui ele faz o retorno da função de acordo com a nota.
    # A função round() arrendonda o número, ajudando a trazer uma nota mais clara para o professor

    roundGrade = round(gradeAverage)

    if roundGrade >= 7:
        return f"aluno está aprovado. A nota dele é: {roundGrade}"
    else:
        return f"aluno está reprovado. A nota dele é: {roundGrade}"


while addTask == 0:
        newNote = input("Digite uma nova nota, escreva (sair) para sair ou escreva (calcule) a média: ")

        if newNote == "sair":
            break

        if newNote == "calcule":

            if len(taskNumber) == 0:
                print("Você não adicionou uma nota para fazer a média");
            else:
                resultAverage = sum(taskNumber);
                resultStudent = checkIfStudentPassed(resultAverage);
                lenTask = len(taskNumber)
                # Para transformar a lista em uma string
                everyNote = ', '.join(str(string) for string in taskNumber)

                print(f"Após calcular as {lenTask} notas, sendo elas {everyNote}. O {resultStudent}")
            break

        

        NumberNote = int(newNote)

        taskNumber.append(NumberNote)


