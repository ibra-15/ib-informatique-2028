liste_decroissant = []
for i in range(200,0,-1):
    liste_decroissant.append(i)
#Tri à bulles
comparaison_bulles= 0
echange_bulles = 0

comparaison_selection= 0
echange_selection = 0

def tri_a_bulles(liste):
    n = len(liste)
    global comparaison_bulles
    global echange_bulles  
    for passage in range(n - 1):  

        echange_effectue = False          # témoin    
        for i in range(n - 1 - passage): 
            
            comparaison_bulles += 1        
            if liste[i] > liste[i + 1]: 
                         
                liste[i], liste[i + 1] = liste[i + 1], liste[i]  
                echange_bulles +=1          
                echange_effectue = True    
        if not echange_effectue:          # c'est trié        
            return liste
    return liste 

#Tri par sélection

def tri_par_selection(liste):    
    n = len(liste)    
    global comparaison_selection
    global echange_selection
    for i in range(n - 1):        
        indice_min = i        # on suppose le premier minimal        
        for j in range(i + 1, n):      # on cherche dans le reste      
            comparaison_selection +=1       
            if liste[j] < liste[indice_min]:                
                indice_min = j         # on mémorise la POSITION        
        if indice_min != i:            # un seul échange par tour            
            liste[i], liste[indice_min] = liste[indice_min], liste[i]    
            echange_selection +=1
    return liste


print(tri_a_bulles(liste_decroissant))
print(tri_par_selection(liste_decroissant))

print(f"Comparaison Tri à bulles : {comparaison_bulles}, Echange Tri à bulles : {echange_bulles}")
print(f"Comparaison Tri par selection : {comparaison_selection}, Echange Tri par selection : {echange_selection}")
