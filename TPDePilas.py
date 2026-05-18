# Creamos la pila con 5 elementos cargados manualmente
pila = []
for i in range(5):
    elemento = input(f"Ingrese el elemento {i+1} de la pila: ")
    pila.append(elemento)

# Objeto a buscar
objetivo = "sable de luz"

# Contador de desapilados
contador = 0
encontrado = False

# Proceso de desapilar hasta encontrar el objetivo
while pila:
    contador += 1
    elemento = pila.pop()
    print(f"Desapilado: {elemento}")
    if elemento == "sable de luz":
        encontrado = True
        break

# Resultado
if encontrado:
    print(f"\nEl objeto '{objetivo}' fue encontrado tras desapilar {contador} elementos.")
else:
    print(f"\nEl objeto '{objetivo}' no estaba en la pila.")

