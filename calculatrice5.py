from tkinter import *

fenetre=Tk()
fenetre.geometry('400x600')

fenetre.title('Calculette de Buket')
fenetre['bg']='white'

fenetre.resizable(height=True, width=True)

# zone pour afficher le résultat du calcul :
texte_resultat= Entry(fenetre, text='', bg='white', font=("Helvetica", 14))  
texte_resultat.pack()

calcul=""  

# fonction pour ajouter un nombre au calcul :
def ajout (symbol):
    global calcul
    calcul+=str(symbol)
    texte_resultat.insert('end', str(symbol))

# fonction pour faire le calcul :
def eval_calcul ():
    global calcul 
    try :
        calcul=str(eval(calcul))
        texte_resultat.delete(0, 'end')
        texte_resultat.insert(0, calcul)
    except :
        effacer()
        texte_resultat.delete(0, 'end')

# fonction pour supprimer un seul element du calcul : 
def effacer ():
    global calcul 
    calcul=""
    texte_final=texte_resultat.get() 
    texte_resultat.delete(0, 'end')
    texte_resultat.insert(0, texte_final[:-1])

bouton_1= Button (fenetre, text='1',bg='white', font=("Helvetica", 14), command=lambda:ajout(1)).place(x=100, y=200)

bouton_2= Button (fenetre, text='2',bg='white', font=("Helvetica", 14), command=lambda: ajout(2)).place(x=150, y=200)

bouton_3= Button (fenetre, text='3',bg='white', font=("Helvetica", 14), command=lambda: ajout(3)).place(x=200, y=200)

bouton_plus= Button (fenetre, text='+',bg='pink', font=("Helvetica", 14), command=lambda: ajout('+')).place(x=250, y=200)

bouton_4= Button (fenetre, text='4',bg='white', font=("Helvetica", 14), command=lambda: ajout(4)).place(x=100, y=250)

bouton_5= Button (fenetre, text='5',bg='white', font=("Helvetica", 14), command=lambda: ajout(5)).place(x=150, y=250)

bouton_6= Button (fenetre, text='6',bg='white', font=("Helvetica", 14), command=lambda: ajout(6)).place(x=200, y=250)

bouton_moins= Button (fenetre, text='-',bg='pink', font=("Helvetica", 14), command=lambda: ajout('-')).place(x=250, y=250)

bouton_7= Button (fenetre, text='7',bg='white', font=("Helvetica", 14), command=lambda: ajout(7)).place(x=100, y=300)

bouton_8= Button (fenetre, text='8',bg='white', font=("Helvetica", 14), command=lambda: ajout(8)).place(x=150, y=300)

bouton_9= Button (fenetre, text='9',bg='white', font=("Helvetica", 14), command=lambda: ajout(9)).place(x=200, y=300)

bouton_fois= Button (fenetre, text='*',bg='pink', font=("Helvetica", 14), command=lambda: ajout('*')).place(x=250, y=300)

bouton_0= Button (fenetre, text='0',bg='white', font=("Helvetica", 14), command=lambda: ajout(0)).place(x=150, y=350)

bouton_C= Button (fenetre, text='C',bg='white', font=("Helvetica", 14), command=effacer).place(x=100, y=350)

bouton_egal= Button (fenetre, text='=',bg='white', font=("Helvetica", 14), command=eval_calcul).place(x=200, y=350)

bouton_diviser= Button (fenetre, text='/',bg='pink', font=("Helvetica", 14), command=lambda: ajout('/')).place(x=250, y=350)

fenetre.bind("<Return>", lambda event: eval_calcul()) 
fenetre.mainloop() 