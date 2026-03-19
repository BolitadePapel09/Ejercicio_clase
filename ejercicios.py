# 1. SUMA DE UNA LISTA

numeros = [1, 2, 3, 4, 5]

suma = 0
for n in numeros:
    suma = suma + n

print("Suma de la lista:", suma)



# 2. RECORRER UNA LISTA

lista = [10, 20, 30, 40]

print("\nElementos de la lista:")
for i in range(len(lista)):
    print(lista[i])



# 3. NÚMEROS PARES DEL 1 AL 100

print("\nNúmeros pares del 1 al 100:")
for i in range(1, 101):
    if i % 2 == 0:
        print(i)



# 4. RECORRIDO SIN REPETICIONES

lista2 = [1, 2, 3, 4]

print("\nCombinaciones sin repetir:")
for i in range(len(lista2)):
    for j in range(len(lista2)):
        if i < j:
            print(lista2[i], lista2[j])



# 5. FUNCIONES (PROMEDIO, MÁXIMO, MÍNIMO)

numeros2 = [5, 10, 15, 20, 25]

def promedio(lista):
    suma = 0
    for n in lista:
        suma = suma + n
    return suma / len(lista)

def maximo(lista):
    mayor = lista[0]
    for n in lista:
        if n > mayor:
            mayor = n
    return mayor

def minimo(lista):
    menor = lista[0]
    for n in lista:
        if n < menor:
            menor = n
    return menor

print("\nResultados de funciones:")
print("Promedio:", promedio(numeros2))
print("Máximo:", maximo(numeros2))
print("Mínimo:", minimo(numeros2))