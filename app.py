def area_cuadrado(lado):
    return lado * lado

def perimetro_cuadrado(lado):
    return 4 * lado

# Aquí pedimos el dato y lo convertimos a número decimal
lado = float(input("Ingresa el valor del lado del cuadrado: "))

print(f"El área es: {area_cuadrado(lado)}")
print(f"El perímetro es: {perimetro_cuadrado(lado)}")