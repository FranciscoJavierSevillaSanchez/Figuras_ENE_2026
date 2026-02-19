import math
# --- FUNCIONES DE VALIDACIÓN (Hotfix mejorado) ---
def pedir_numero(mensaje):
    while True:
        try:
            entrada = input(mensaje)
            valor = float(entrada)
            return valor
        except ValueError:
            print("⚠️  ¡ERROR! Debes ingresar solo números.")

# --- LÓGICA DEL CUADRADO ---
def area_cuadrado(lado):
    return lado * lado

def perimetro_cuadrado(lado):
    return 4 * lado

# --- LÓGICA DEL RECTÁNGULO ---
def area_rectangulo(base, altura):
    return base * altura

def perimetro_rectangulo(base, altura):
    return 2 * (base + altura)

# --- TRIÁNGULO: Solo Área ---
def area_triangulo(base, altura):
    return (base * altura) / 2

# --- TRIÁNGULO: Solo Perimetro ---
def perimetro_triangulo(lado1, lado2, lado3):
    return lado1 + lado2 + lado3

# --- LÓGICA DEL CÍRCULO ---
def area_circulo(radio):
    return math.pi * (radio ** 2)

def perimetro_circulo(radio):
    return 2 * math.pi * radio

# --- EJECUCIÓN DEL PROGRAMA ---
print("\n--- CÁLCULO DE CUADRADO ---")
# Usamos la función pedir_numero para no repetir el while
lado = pedir_numero("Ingresa el lado del cuadrado: ")
print(f"Área: {area_cuadrado(lado)}")
print(f"Perímetro: {perimetro_cuadrado(lado)}")

print("\n--- CÁLCULO DE RECTÁNGULO ---")
base = pedir_numero("Ingresa la base del rectángulo: ")
altura = pedir_numero("Ingresa la altura del rectángulo: ")
print(f"Área: {area_rectangulo(base, altura)}")
print(f"Perímetro: {perimetro_rectangulo(base, altura)}")

print("\n--- CÁLCULO DE TRIÁNGULO ---")
base = pedir_numero("Ingresa la base del triángulo: ")
altura = pedir_numero("Ingresa la altura del triángulo: ")
print(f"Área: {area_triangulo(base, altura)}")

print("--- Perímetro del Triángulo ---")
l1 = pedir_numero("Lado 1: ")
l2 = pedir_numero("Lado 2: ")
l3 = pedir_numero("Lado 3: ")
print(f"Perímetro: {perimetro_triangulo(l1, l2, l3)}")

print("\n--- CÁLCULO DE CÍRCULO ---")
radio = pedir_numero("Ingresa el radio del círculo: ")
print(f"Área: {area_circulo(radio):.2f}")      ###### El :.2f es para mostrar solo 2 decimales
print(f"Perímetro: {perimetro_circulo(radio):.2f}")

