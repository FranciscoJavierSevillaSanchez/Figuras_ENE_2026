# --- FUNCIONES DE VALIDACIÓN (Tu Hotfix mejorado) ---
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

# --- LÓGICA DEL RECTÁNGULO (Nueva Feature) ---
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