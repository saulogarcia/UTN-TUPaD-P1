# 1 funcion factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# 2 funcion fibonacci
def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# 3 funcion potencia
def potencia(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencia(base, exponente - 1)

# 4 funcion decimal a binario
def decimal_a_binario(decimal):
    if decimal == 0:
        return ""
    else:
        return decimal_a_binario(decimal // 2) + str(decimal % 2)

print(decimal_a_binario(10))

# 5 es palindromo
def es_palindromo(palabra):
    palabra = palabra.lower().strip()
    if len(palabra) <= 1:
        return True
    else:
        return palabra[0] == palabra[-1] and es_palindromo(palabra[1:-1])

# 6 suma de n digitos
def suma_digitos(numero):
    if numero == 0:
        return 0
    else:
        return numero % 10 + suma_digitos(numero // 10)

# 7 contar bloques
def contar_bloques(numero):
    if numero == 1:
        return 1
    else:
        return numero + contar_bloques(numero - 1)

# 8 contar digitos
def contar_digitos(numero,digito):
    if numero == 0:
        return 0
    else:
        return (1 if numero % 10 == digito else 0) + contar_digitos((numero // 10), digito)


# Funciones auxiliares
# funcion para solicitar un numero positivo
def solicitar_numero(mensaje):
    while True:
        numero = int(input(mensaje))
        if numero < 0:
            print("El numero debe ser positivo")
        else:
            return numero

# funcion para solicitar un digito
def solicitar_digito(mensaje):
    while True:
        digito = int(input(mensaje))
        if digito < 0 or digito > 9:
            print("El digito debe ser un numero entre 0 y 9")
        else:
            return digito

def menu():
    while True:
        print("")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Potencia")
        print("4. Decimal a binario")
        print("5. Es palindromo")
        print("6. Suma de n digitos")
        print("7. Contar bloques")
        print("8. Contar digitos")
        print("9. Salir")
        opcion = int(input("Ingrese el numero de la opcion: "))
        match opcion:
            case 1:
                print(factorial(solicitar_numero("Ingrese un numero para calcular el factorial: ")))
            case 2:
                print(fibonacci(solicitar_numero("Ingrese un numero para calcular el fibonacci: ")))
            case 3:
                print(potencia(solicitar_numero("Ingrese la base: "), solicitar_numero("Ingrese el exponente: ")))
            case 4:
                print(decimal_a_binario(solicitar_numero("Ingrese un numero para convertir a binario: ")))
            case 5:
                print(es_palindromo(input("Ingrese una palabra para verificar si es palindromo: ")))
            case 6:
                print(suma_digitos(solicitar_numero("Ingrese un numero para sumar sus digitos: ")))
            case 7:
                print(contar_bloques(solicitar_numero("Ingrese un numero para contar sus bloques: ")))
            case 8:
                print(contar_digitos(solicitar_numero("Ingrese un numero para contar sus digitos: "), solicitar_digito("Ingrese un digito para contar: ")))
            case 9:
                print("Adios")
                break
            case _:
                print("Opcion no valida")

menu()