# PASO 1. Ingresar la edad del cliente.
edad = int(input("Por favor, ingrese la edad del cliente: "))

# PASO 2. Comparar la edad del cliente con la edad mínima para poder ingresar (18 años).
permitido = True if edad >= 18 else False

# PASO 3. Mostrar si el cliente puede ingresar a la discoteca.
if permitido:
    print("El cliente puede ingresar a la discoteca.")
else:
    print("Lo sentimos, pero el cliente no puede ingresar.")
