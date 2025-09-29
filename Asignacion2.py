#############################################################################
# Nombre:           Asignacion2.py                                          #
# Autor:            Félix Francisco Grullón Pérez                           #
# Fecha creacion :  27/09/2025                                              #
#############################################################################

from datetime import date
import time
from colorama import Fore, Style, init, Back

# Inicializar para colorama
init()

###############################################################################
# CONFIGURACIONES
###############################################################################

# imprimir errores
def printRed(texto):
    print(Fore.RED + str(texto) + Style.RESET_ALL)
#imprimir menu
def printGreen(texto):
    print(Fore.GREEN + str(texto) + Style.RESET_ALL)

#imprimir cli usuario e informaciones
def printYellow(texto):
    print(Fore.YELLOW + str(texto) + Style.RESET_ALL)

#imprimir resultados de consultas
def printCyan(texto):
    print(Fore.CYAN + str(texto) + Style.RESET_ALL)

###############################################################################
# DECORADORES
###############################################################################

#PRESTAR
def verificar_disponibilidad(funcion):
    def wrapper(*args, **kwargs):
        isbn = args[0]
        if not next((True for libro in libros if libro[0].lower() == isbn.lower() and libro[4]), False):
            raise ValueError("El libro no está disponible")
        return funcion(*args, **kwargs)
    return wrapper


#DEVOLVER
def verificar_disponibilidad_devolver(funcion):
    def wrapper(*args, **kwargs):
        isbn = args[0]
        if not next((True for libro in libros if libro[0].lower() == isbn.lower() and not libro[4]), False):
            raise ValueError("El libro está disponible")
        return funcion(*args, **kwargs)
    return wrapper

###############################################################################
# DICCIONARIOS
###############################################################################


libros = [
    ["ISBN123", "El señor de los anillos", "J.R.R. Tolkien", 1954, True],
    ["ISBN456","1984" ,"George Orwell", 1949, True],
    ["ISBN789", "Orgullo y prejuicio", "Jane Austen", 1813, True]
]

autores = {
    "J.R.R. Tolkien": ["ISBN123"],
    "George Orwell": ["ISBN456"],
    "Jane Austen": ["ISBN789"]
}

###############################################################################
# FUNCIONES
###############################################################################

prestamos = {}

@verificar_disponibilidad
def prestar_libro(isbn):
    prestamos[isbn] = date.today()
    for libro in libros:
        if libro[0].lower() == isbn.lower():
            libro[4] = False

@verificar_disponibilidad_devolver
def devolver_libro(isbn):
    if isbn in prestamos:
        del prestamos[isbn]
        for libro in libros:
            if libro[0].lower() == isbn.lower():
                libro[4] = True


def libros_por_isbn(isbn):
        try:
            yield next(libro for libro in libros if libro[0].lower() == isbn.lower())
        except StopIteration:
            printRed("Oops!  libro no encontrado  Try again...")   


def libros_por_titulo(titulo):
    try:
        yield next(libro for libro in libros if titulo.lower() in libro[1].lower())
    except StopIteration:
        printRed("Oops!  libro no encontrado  Try again...")    



def libros_por_autor(autor):
    try:
#        libro = next(libro for libro in libros if libro[2] == autor)
        libro = [libro for libro in libros if autor.lower() in libro[2].lower()]

        for l in libro:
            yield  str(l)

    except StopIteration:
        printRed("Oops!  libro no encontrado  Try again...")     


def libros_por_anio(anio):
    try:
        yield next(libro for libro in libros if libro[3] == int(anio))
    except ValueError:
        printRed("El valor ingresado no es un número válido.")
    except StopIteration:
        printRed("Oops!  libro no encontrado  Try again...")    



def libros_por_disponibilidad(dispo):
    try:
        libro = [libro for libro in libros if libro[4] == dispo]

        for l in libro:
            yield Fore.CYAN + str(l) + Style.RESET_ALL
    except StopIteration:
        print("Oops!  libro no encontrado  Try again...")    


# Ejemplo de uso:
#prestar_libro("ISBN123")
#devolver_libro("ISBN123")

     
# for libro in libros_por_isbn('ISBN789'):
#     print(libro)
   
# for libro in libros_por_titulo('George Orwell'):
#     print(libro)

# for libro in libros_por_autor('George Orwell'):
#     print(libro)


# for libro in libros_por_anio(1813):
#     print(libro)


# for libro in libros_por_disponibilidad(True):
#     print(libro)

# for libro in libros_por_disponibilidad(False):
#     print(libro)


#################################################################################
# FUNCIONES DE OCIONES DE MENU                                                  #
#################################################################################

def Autor():

    while True:

        dato = input(Fore.YELLOW +"Introduce el nombre del autor (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printYellow(f"Procesando: {dato}")

        resultado = list(libros_por_autor(dato))

        if resultado:
            for libro in resultado:
                printCyan(libro)
        else:
            printYellow("INFO: ¡No tenemos registros con el patrón de busqueda!")

        print()
        #input("Enter para volver al menú...")

def Titulo():
    while True:

        dato = input(Fore.YELLOW + "INTRODUCE EL TITULO DEL LIBRO (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printCyan(f"Procesando: {dato}")

        for libro in libros_por_titulo(dato):
            printCyan(libro)
        print()
        #input("Enter para volver al menú...")


def Año():
    while True:

        dato = input(Fore.YELLOW + "INTRODUCE EL ANIO DE PUBLICACION DEL LIBRO (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printYellow(f"Procesando: {dato}")

        for libro in libros_por_anio(dato):
            printCyan(libro)
        print()
        #input("Enter para volver al menú...")

def isbn():
    while True:

        dato = input(Fore.YELLOW + "Introduce el ISBN (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printYellow(f"Procesando: {dato}")

        for libro in libros_por_isbn(dato):
            printCyan(libro)
            
        print()
        #input("Enter para volver al menú...")


def Disponibles():
    resultado = list(libros_por_disponibilidad(True))

    if resultado:
        for libro in resultado:
            print(libro)
    else:
        printYellow("INFO: No tenemos libros Disponibles")

    print()
    input(Fore.YELLOW + "Enter para volver al menú..."+ Style.RESET_ALL)





def No_Disponibles():

    resultado = list(libros_por_disponibilidad(False))

    if resultado:

        for libro in resultado:
            print(libro)
    else:
        printYellow("INFO: No tenemos libros PRESTADOS, se encuentran todos DISPONIBLES")

    print()
    input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)



def Prestar_Libro():
    while True:

        dato = input(Fore.YELLOW +"INTRODUCE EL ISBN DEL LIBRO A PRESTAR (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printYellow(f"Procesando: {dato}")

        try:
            prestar_libro(dato)
        
            for libro in libros_por_isbn(dato):
                print(libro)

        except ValueError as e:
            print(Fore.RED + "Error" + Style.RESET_ALL, e)


def Devolver_Libro():
    while True:

        dato = input(Fore.YELLOW +"INTRODUCE EL ISBN DEL LIBRO A RETORNAR (0 para volver al menu anterior): " + Style.RESET_ALL)
        if dato == "0":
            #return
            break
        printYellow(f"Procesando: {dato}")

        try:
            devolver_libro(dato)
        
            for libro in libros_por_isbn(dato):
                print(libro)

        except ValueError as e:
            #print(Fore.RED + "Error" + Style.RESET_ALL, e)
            print(Fore.RED + "Error", e)
            print("" + Style.RESET_ALL)

        print()


def Prestamos():

    if not prestamos:
        printYellow("INFO: No tenemos préstamos registrados.")
    else:
        printCyan("Lista de préstamos de libros:")
        for isbn, fecha in prestamos.items():
            printCyan(f"- {isbn} - {fecha}")

    print()
    input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)




def salir():
    printYellow("¡Hasta luego!") 
    exit()

menu_opciones = {
    "1": Autor,
    "2": Titulo,
    "3": Año,
    "4": isbn,
    "5": Disponibles,
    "6": No_Disponibles,
    "7": Prestar_Libro,
    "8": Devolver_Libro,
    "9": Prestamos,
    "0": salir
}

def menu():


        while True:
            print(Fore.GREEN + r"""
                       .--.                   .---.
                   .---|__|           .-.     |~~~|
                .--|===|--|_          |_|     |~~~|--.
                |  |===|  |.\     .---!~|  .--|   |--|
                |%%|   |  |. \    |===| |--|%%|   |  |
                |%%|   |  |\. \   |   | |__|  |   |  |
                |  |   |  | \ .\  |===| |==|  |   |  |
                |  |   |__|  \. \ |   |_|__|  |~~~|__|
                |  |===|--|   \. \|===|~|--|%%|~~~|--|
                ^--^---'--^    `-'`---^-^--^--^---'--'
                        === MENÚ PRINCIPAL ===
                        =====MI BIBLIOTECA====
            """ + Style.RESET_ALL)


            printGreen("\n================= FILTROS DISPONIBLES PARA CONSULTAS===================")

            for clave, funcion in menu_opciones.items():
                if clave == "0":
                    printGreen("0. Salir" )
                else:
                    printGreen(f"{clave}. {funcion.__name__}")

            opcion = input(Fore.YELLOW + "Elige una opción: " + Style.RESET_ALL)
            accion = menu_opciones.get(opcion)
            if accion:
                accion()
            else:
                printRed("Opción inválida.")
                time.sleep(2)

menu()