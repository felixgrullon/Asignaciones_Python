#############################################################################
# Nombre:           validarContrasena.py                                    #
# Autor:            Félix Francisco Grullón Pérez                           #
# Fecha creacion :  21/09/2025                                              #
#############################################################################


#############################################################################
# CONFIGURACIONES                                                           #
#############################################################################

LONGITUD = 8
VALIDAR_LONGITUD = True
VALIDAR_MINUSCULA = True
VALIDAR_MAYUSCULA = True
VALIDAR_ESPACIOS = True  
VALIDAR_NUMEROS = True  
VALIDAR_C_ESPECIALES = True  


#############################################################################
# FUNCIONES                                                                 #
#############################################################################

def validar_longitud(passwd):
    if (VALIDAR_LONGITUD):
        if len(passwd) >= LONGITUD:
            return True
        else:
            errores.append(f"- Debe tener al menos {LONGITUD} caracteres.")
            return False
    return True

def validar_minuscula(passwd):
    if (VALIDAR_MINUSCULA):
        for caracter in passwd:
            if caracter.islower():
                return True
        errores.append("- Debe contener al menos una letra minúscula.")
        return False
    return True

def validar_mayuscula(passwd):
    if (VALIDAR_MAYUSCULA):
        for caracter in passwd:
            if caracter.isupper():
                return True
        errores.append("- Debe contener al menos una letra mayúscula.")
        return False
    return True

def validar_espacios(passwd):
    if (VALIDAR_ESPACIOS):
        for caracter in passwd:
            if caracter.isspace():
                errores.append("- No debe contener espacios en blanco.")
                return False
        return True
    return True 

def validar_numeros(passwd):
    if (VALIDAR_NUMEROS):
        for caracter in passwd:
            if caracter.isdigit():
                return True
        errores.append("- Debe contener al menos un número.")
        return False
    return True

def validar_especiales(passwd):
    if (VALIDAR_C_ESPECIALES):
        for caracter in passwd:
            if not caracter.isalnum():
                return True
        errores.append("- Debe contener al menos un carácter especial.")
        return False
    return True 


def validar_contrasena(passwd: str):
    global errores
    errores = []  # reiniciar cada vez

    funciones = [
        validar_longitud,
        validar_minuscula,
        validar_mayuscula,
        validar_espacios,
        validar_numeros,
        validar_especiales,
    ]

    resultados = [fn(passwd) for fn in funciones]
    
    #print(resultados)
    
    if all(resultados):
        return True
    else:
        return False
    
#############################################################################
# PRUEBAS                                                                   #
#############################################################################

#pw = "Abcefgefg1$"

# print("longitud")
# print(validar_longitud(pw))
# print("minusculas")
# print(validar_minuscula(pw))
# print("mayusculas")
# print(validar_mayuscula(pw))
# print("espacios")
# print(validar_espacios(pw))
# print("num")
# print(validar_numeros(pw))
# print("especial")
# print(validar_especiales(pw))

#print(validar_contrasena(pw))




#############################################################################
# SALIDA PARA USUARIO                                                       #
#############################################################################

while True:
        passwd = input("Ingrese su contraseña: ")
        resultado = validar_contrasena(passwd)
        
        if resultado:
            print("Contraseña válida y segura")
            break
        else:
            print("La contraseña no es segura:\n" + "\n".join(errores))
