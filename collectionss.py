#Para crear una lista se usan []
#Se crea la variable myFruitList y segurdan frutas (nombres) en ella
myFruitList = ["apple", "banana", "cherry"]

#Se imprime la lista de frutas
print(myFruitList)

#Se imprime el tipo de datos que contierne la lista
print(type(myFruitList))

# Se imprime el posición de la lista almacenada en la variable myFruitList, que sería apple
print(myFruitList[0])
# Se imprime el posición de la lista almacenada en la variable myFruitList, que sería banana
print(myFruitList[1])
# Se imprime el posición de la lista almacenada en la variable myFruitList, que sería cherry
print(myFruitList[2])

#Vamos a cambiar el valor de la lista en su posición [2] que antes era cherry y ahora será orange
myFruitList[2] = "orange"

# Se imprime la nueva lista completa ya con el cambio
print(myFruitList)

#Para crear una Tupla se utilizan parentesis en lugar de []
#Creamos la variable myFinalAnswerTuple
myFinalAnswerTuple = ("apple", "banana", "pineapple")

#Se imprime la Tupla completa
print(myFinalAnswerTuple)

#Imprimimos el tipo de dato de la variable 
print(type(myFinalAnswerTuple))

#Imprimimos el primer de la tupla que es apple
print(myFinalAnswerTuple[0])
#Imprimimos el primer de la tupla que es banana
print(myFinalAnswerTuple[1])
#Imprimimos el primer de la tupla que es pineapple
print(myFinalAnswerTuple[2])

#Se crea un Diccionario utilizando {} y dentro de ellas se crea una clave y un valor. La clave u elvalor van separados por : y luego de cada clave valorse separa del siguiento con ,
# Creamos el diccionario myFavoriteFruitDictionary con las siguientes claves "Akua", "Saanvi", "Paulo" y sus correspondientes valores "apple", "banana", "pineapple"
myFavoriteFruitDictionary = {
  "Akua" : "apple",
  "Saanvi" : "banana",
  "Paulo" : "pineapple"
}

# Imprimimos el diccionario completo 
print(myFavoriteFruitDictionary)

# Imprimimos el tipo de variable de myFavoriteFruitDictionary 
print(type(myFavoriteFruitDictionary))

# Imprimimos el valor de la clave "Akua"
print(myFavoriteFruitDictionary["Akua"])

# Imprimimos el valor de la clave "Saanvi"
print(myFavoriteFruitDictionary["Saanvi"])

# Imprimimos el valor de la clave "Paulo"
print(myFavoriteFruitDictionary["Paulo"])













