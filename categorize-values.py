#Se crea la lista en la variable myMixedTypeList y se guardan diferentes tipos de datos
myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

#El ciclo for se encarga de mirar cada uno de los elementos de la lista
for item in myMixedTypeList:
    
    #En esta impresión se muestran cada uno de los elementos de la lista, priero el valor y despues el tipo de dato                                  
    print("{} is of the data type {}".format(item,type(item)))