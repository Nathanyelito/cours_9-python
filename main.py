def exo_rappel():
    my_int = 32
    my_float = 3.2
    my_boolean_v1 = True and False #1*0 = 0 --> False
    my_boolean_v2 = True * False #1*0 = 0 --> False

    pretty_sentence = f"""En résumé :
        -my_int : {my_int}
        -my_float : {my_float}
        -my_boolean_v1 : {my_boolean_v1}
        -my_boolean_v2 : {my_boolean_v2}
    """
    print(pretty_sentence)
#exo_rappel()
def parcourir_list():

    lst_1 = [9,7,5,1,2,4,3]
    lst_2 = [90,70,50,10,20,40,30]
    lst_3 = []
    for i in range(len(lst_1)):
        temp_1 = lst_1[i]
        temp_2 = lst_2[i]
        sum_var = temp_1+temp_2
        lst_3.append(sum_var)
    print(f"lst_1 : {lst_1}")
    print(f"lst_2 : {lst_2}")
    print(f"lst_3 : {lst_3}")  


board = [["*","*","*"],
         ["*","*","*"],
         ["*","*","*"]
         ]

gameOver = False
player = 1
while not gameOver:
    row = int(input("Choisis la ligne (0-2) : "))
    col = int(input("Choisis la colonne (0-2) : "))
   
    #MAJ de la board
    board[row][col] = "0" if player == 1 else "X"


    #MAJ gameOver
    #CHECK LIGNES
    for i in range(0,3):
        current_row = board[i]
        if current_row[0]==current_row[1] and current_row[0]==current_row[2]:
            gameOver = True

        #CHECK COLONNES
    for i in range(0,3):
        current_row = board[i]
        if board[0][i]==board[1][i] and board[1][i]==board[2][i]:
            gameOver = True


    #MAJ du joueur
    if player==1:
        player = 2
    else:
        player = 1