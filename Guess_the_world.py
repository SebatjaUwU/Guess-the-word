import random

#Palabras seleccionadas
palabras = ["Zanahoria",'Manzana','Pera','Jugo']
#Se eligue una palabra
palabra_secreta = random.choice(palabras).lower()
#Se crea un arreglo en la cantidad de Letras * _
Letras_adivinadas = ["_"] * len(palabra_secreta)
#Cantidad de intentos
intentos = 6

print("¡Bienvenido a adivina la palabra!")
print("Tienes " , intentos , "Intentos para adivinar la palabra")
#Pone en _ Todas las letras que debe adivininar el usuario
print(" ".join(Letras_adivinadas))
##Mientras que tenga mas intentos y haya palabras por buscar dentro 
while intentos > 0 and "_" in Letras_adivinadas:
    letra  = input("ingresa una letra").lower()
    # Devuelve un valor enumerado 1,2,3,4,5 etc...
    if letra in palabra_secreta:
        for i,l in enumerate(palabra_secreta):
             if l == letra:
                 
                 Letras_adivinadas[i] = letra
                 print("!Correcto")
    else:
         intentos -= 1
         print("Incorrecto. Te quedan", intentos, "intentos.")
    print(" ".join(Letras_adivinadas))

if "_" not in Letras_adivinadas:
    print("Ganaste la palabra era" , palabra_secreta)
else:
    print("Talvez la siguiente lo obtengas la palabra era" , palabra_secreta)