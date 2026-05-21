Trabajos prácticos 5 y 22

  5:
# Diccionario romano
    valores = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    total = 0
    i = 0
    
    while i < len(romano):
        # Si no estamos en el ultimo caracter y el actual es menor que el siguiente
        if i + 1 < len(romano) and valores[romano[i]] < valores[romano[i+1]]:
            total += valores[romano[i+1]] - valores[romano[i]]
            i += 2  # saltamos dos posiciones
        else:
            total += valores[romano[i]]
            i += 1
    
    return total

#ejemplo
print(romano_a_decimal("XV"))    
print(romano_a_decimal("IX"))
