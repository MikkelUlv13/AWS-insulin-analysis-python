#Siempre que se importa una librería debe ir al principio del código
import random


#Un ciclo while es un bucle que va a recorrer hasta que no se cumpla la condición
#Se crea la variable numerop pidiendo al usuario que escriba cero (0)
numero = input("Escriba el numero 0 y despues presione enter: ")

#Convertimos la variabnle número de str a int
numero = int(numero)

#Se verifica que lo que hay en la variable numero sea menor a 10
while numero < 10:
    # Se incrementa el valor de numero
    numero = numero + 1
    # Si numero es menor que 10 se imprime su valor
    print(numero)
    
#-----------------------------------------------------------------------------------------------
# Vamos a conmstruir la tabla de multiplicar de un número

numero = input("Escriba el numero a multiplicar menor o igual a 10 y despues presione enter: ")

#Convertimos la variabnle número de str a int
numero = int(numero)

#multiplicador
multiplicador = 0

#Se verifica que lo que hay en la variable numero sea menor a 10
while multiplicador < 10:
    # Se incrementa el valor de multiplicador
    multiplicador = multiplicador + 1
    #Valor de multiplicación
    multiplicacion = numero * multiplicador
    # Se imprime el valor si es menor a 10
    print(numero, " * ", multiplicador, " = ", multiplicacion)
    
    #La manera de imprimir tambien con F string
    print(f"{numero} * {multiplicador} = {multiplicacion} ")
    
#---------------------------------------------------------------------------------------------------------------

#Se realizan dos impresiones
print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

# La librería Random genera numero aleatorio desde un numero inicial hasta numero final
number = random.randint(1,10)

#Se crea la variable isGuessRight y se guarda un valor bolleano (False)
isGuessRight = False

# Mientras la vartiable sea diferente de verdadero se ejecuta el código
while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")
    #Mientras el valor de la variable guess sea un entero exactamente igual al valor de la variable number
    if int(guess) == number:
        #Imprime que ganamos
        print("You guessed {}. That is correct! You win!".format(guess))
        #La variable se pasa a verdadero para terminar el ciclo while--
        isGuessRight = True
        #Si la variable guess noi es exactamente igual a la variable isGuessRight imprime intentalo de nuevo
    else:
        print("You guessed {}. Sorry, that isn’t it. Try again.".format(guess))