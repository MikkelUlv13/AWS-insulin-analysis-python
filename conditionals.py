# Se creará un código validador para saber si se puede ingresar o no a una fiesta, es importante agregar que para accesar se debe ser mayor de edad.
#Se crea una variable llamada edad donde se guardará el valor escrito por el usuario
edad = input("¿Qué edad tienes? ")

# Convertimos la variable entrada a entero debido a que cuando se ingresa el dato el valor guardado es el de texto
edad = int(edad)

# Se commpara si la edad es mayor o menor a 18 años
if edad >= 18:
    #Imprime que lo deje entrar
    print("Puedes accesar")
else:
    #Si no se cumple la condición mayor o igual a 18 no enrtra
    print("Lo siento, no puedes accesar")

# Ahora se validará si la persona es mayor de edad y además tiene más de 600 pesos
#Se crea la variable edad y se guarda lo que escriba el usuario
edad = input("¿Qué edad tienes? ")
edad = int(edad)
dinero = input("¿Con cuanto dinero cuenta? ")
dinero = int(dinero)


if edad >= 18:
    #Verificacipón si cuenta con el dinero
    if dinero >= 600:
        print("Puedes accesar")
    else:
            #Como no tiene el dinero no puede accesar
        print("Disculpe, pero no puede accesar")
else:
    print("Lo siento no tiene la edad mínima para accesar")
    

# VERSION 2

if edad >= 18 and dinero >= 600:
    print("V2 Puede entrar")
else:
    print("V2 Lo siento, no puede accesar")

#-----------------------------------------------------------------------    
# CONDICIONAl con múltiples comparaciones

dinero = input("Escriba el dinero con el que cuenta: ")

dinero = int(dinero)

if dinero <100:
    print("Le compro unas galletas")
    
elif dinero >= 100 and dinero <= 200:
    print("Le compro unos chocolates")
    
elif dinero > 200 and dinero >= 300:
    print("Le compro unas 300 picafresas")
    
else:
    print("Le compro sus besos")
    
#-----------Laboratorio 7--------------
#Creamos la variable userReply y en ella guardamos lo que escribe el usuario
userReply = input("Do you need to ship a package? (Enter yes or no) ")

#Si lo que hay dentro de la variable userReply es exactamente a "yes"
if userReply == "yes":
    # imprime que nos puede ayudar
    print("We can help you ship that package!")
#De lo contrario dice que no
else:
    print("Please come back when you need to ship a package. Thank you.")

#En la variable userReply vamos a guardar una de estas opciones stamps, envelope, or copy, que deben de ser escritas en la consola. Si no se escribe ninguna de ellas imprimimos un mensaje de despedida
userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")

#Si userReply es exactamente igual a stamps imprime el mensaje con stamps
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
    
#Si userReply es exactamente igual a envelope imprime el mensaje con envelope
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")

#Si userReply es exactamente igual a copy imprime el mensaje con copy
elif userReply == "copy":
    # Se crea la variable copies y se almacena el numero de copias que desea crear el usuario
    copies = input("How many copies would you like? (Enter a number) ")
    #Imprime el número de copies
    print("Here are {} copies.".format(copies))
    
else:
    #Se imprime el mensaje de despedida
    print("Thank you, please come again.")






