def area_cuadrado(lado):
    return lado * lado

def perimetro_cuadrado(lado):
    return 4 * lado

# --- INICIO DEL HOTFIX ---
while True:
    try:
        # Intentamos convertir lo que escriba el usuario a float
        entrada = input("Ingresa el valor del lado del cuadrado: ")
        lado = float(entrada)
        break  # ¡Éxito! Salimos del ciclo si no hubo error
    except ValueError:
        # Si hubo error (metieron letras), mostramos alerta y repetimos
        print("⚠️  ¡ERROR! Debes ingresar solo números. Inténtalo de nuevo.")
# --- FIN DEL HOTFIX ---

print(f"El área es: {area_cuadrado(lado)}")
print(f"El perímetro es: {perimetro_cuadrado(lado)}")