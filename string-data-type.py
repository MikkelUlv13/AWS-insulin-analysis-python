#Creamos la variable mySrting y se guarda el texto this is a string
myString = "This is a string."

# Se imprime el valor de la variable myString
print(myString)

#Imprimimos el tipo de dato que esta dentro de la variable myString
print(type(myString))

#Imprimimos el valor de la viable myString, un texto y finalmente el tipo de dato de la vartiable myString
print(myString + " is of the data type " + str(type(myString)))

#Se crea la variable firstString y dentro de ella se guarda el valor de "water"
firstString = "water"

#Se crea la variable firstString y dentro de ella se guarda el valor de "fall"
secondString = "fall"

#Se crea la variable firstString y dentro de ella se guarda el valor concatenado (unido) de las variables firstString + secondString
thirdString = firstString + secondString

#Se imprime el valor de la variable thirdString
print(thirdString)

# Creamos la variable name y usando la función input vamos a almacenar lo que escriba el usuario por consola
name = input("What is your name? ")

#Imprimimos el valor de la variable name
print(name)

# Creamos la variable name y usando la función input vamos a almacenar lo que escriba el usuario por consola
color = input("What is your favorite color?  ")

# Creamos la variable name y usando la función input vamos a almacenar lo que escriba el usuario por consola
animal = input("What is your favorite animal?  ")

#Para imprimir usando FORMAT vamos a poner un cocrchete {} por cada variable y el format pone el valor de las variables en el orden que las estamos declarando
print("{}, you like a {} {}!".format(name,color,animal))


















