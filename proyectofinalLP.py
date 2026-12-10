"""
A continuacion se muestra un generador seguro de contraseñas, el cual genera una
contraseña aleatoria utilizando el modulo secrets, siendo mas seguro que el modulo random
ya que este ultimo no es criptogaficamente seguro.
Ademas se utiliza el modulo string para obtener los caracteres que se pueden utilizar en la contraseña.
"""
import string
import secrets
from secrets import choice                                                     #Importa solo la funcion choice del modulo secrets, la cual sirve para elegir un elemento al azar de una lista de elementos.
from string import punctuation, ascii_letters, digits                          #Importa solo las funciones punctuation, ascii_letters y digits del modulo string, las cuales sirven para obtener los caracteres especiales, letras del abecedario y digitos respectivamente.

letra= "ñÑ"                                                                    # Representa las letras ñ y Ñ, ya que no estan incluidas en el modulo string
letras_delabecedario= string.ascii_letters                                     # Representa todas las letras del alfabeto en mayusculas y minusculas
digitos= string.digits                                                         # Representa todos los digitos del 0 al 9
caracteres_especiales= string.punctuation                                      # Representa todos los caracteres especiales como !, @, #, $, %, ^, &, *, (, ), _, +, etc.

"""Tupla de grupos de caracteres para la contraseña, es decir, se agrupan todas las variables que se pueden utilizar en la contraseña en una sola tupla, para poder acceder a ellos de manera mas facil y rapida."""
grupos_caracteres = (
    letras_delabecedario,
    digitos,
    caracteres_especiales,
    letra
)

def generar_contrasena(longitud):                       
    """
    Genera una contraseña aleatoria de la longitud especificada por el usuario.
    La contraseña contiene letras mayúsculas, minúsculas, dígitos y caracteres especiales.
    """
    caracteres = (                                                              #Concatena todos los grupos de caracteres en una sola cadena de caracteres, es decir, une todas las letras del abecedario, los digitos, los caracteres especiales y las letras ñ y Ñ en una sola cadena de caracteres.
            grupos_caracteres[0]                                                 #Indice 0 de la tupla grupos_caracteres, que representa todas las letras del abecedario en mayusculas y minusculas
            + grupos_caracteres[1]                                                #Indice 1 de la tupla grupos_caracteres, que representa todos los digitos del 0 al 9
            + grupos_caracteres[2]                                                 #Indice 2 de la tupla grupos_caracteres, que representa todos los caracteres especiales como !, @, #, $, %, ^, &, *, (, ), _, +, etc.
            + grupos_caracteres[3]                                                  #Indice 3 de la tupla grupos_caracteres, que representa las letras ñ y Ñ
        )
    contrasena = ""                                                             # Almacena aquí la contraseña que se irá formando
    for _ in range(longitud):                                                   # Itera la cantidad de veces especificada por la longitud de la contraseña
            contrasena += secrets.choice(caracteres)                            # Selecciona un caracter aleatorio de la lista de caracteres, es decir, elige un caracter al azar de la lista de caracteres y lo agrega a la contraseña, +- sirve para concatenar la contraseña con el caracter elegido al azar.
    return contrasena

longitud = int(input("Caracteres(entre 8 y 64): "))                             #Solicita al usuario la longitud de la contraseña que desea generar

if longitud < 8 or longitud > 64:                                               #Si la longitud cumple el requisito, se asigna el valor verdadero y se imprime la contraseña, el or sirve para que se cumpla cualquiera de las dos condiciones, si es menor que 8 o mayor que 64.
    print("La longitud debe estar entre 8 y 64 caracteres")                     #Si no cumple con el requisito, se imprime, la longitud debe estar entre 8 y 64 caracteres

    while longitud < 8 or longitud > 64:                                        #Sirve para repetir la solicitud de longitud mientras el usuario introduzca un número menor que 8 o mayor que 64.
        longitud = int(input("Vuelve a ingresar la longitud(entre 8 y 64): "))  #Solicita al usuario que vuelva a ingresar la longitud de la contraseña, mientras no cumpla con el requisito de estar entre 8 y 64 caracteres.

print("Contraseña generada:", generar_contrasena(longitud))                      #Imprime la contraseña generada por la función generar_contrasena, utilizando la longitud especificada por el usuario.