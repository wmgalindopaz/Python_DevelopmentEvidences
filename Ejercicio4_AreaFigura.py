"""Ejercicio sobre hallar el Área de la Figura"""

import math  # Importamos la librería matemática

print("=== Cálculo del área de la figura A ===")
print("La figura está formada por dos triángulos rectángulos y una semicircunferencia.\n")

# Repetir hasta que los datos sean válidos
while True:
    # --- Entrada de datos ---
    try:
        H = float(input("Ingrese el valor de la hipotenusa (H): "))
        R = float(input("Ingrese el valor del cateto o radio (R): "))

        # --- Validaciones ---
        if H <= 0 or R <= 0:
            print("❌ Error: los valores deben ser positivos.\n")
            continue
        if H <= R:
            print("❌ Error: la hipotenusa debe ser mayor que el cateto.\n")
            continue

        # --- Cálculos ---
        a = math.sqrt(H**2 - R**2)                  # Cateto faltante
        area_triangulo = (R * a) / 2                # Área de un triángulo
        area_triangulos = 2 * area_triangulo        # Área de los dos triángulos
        area_semicirculo = (math.pi * R**2) / 2     # Área de la semicircunferencia
        area_total = area_triangulos + area_semicirculo  # Suma total

        # --- Resultados ---
        print("\n=== Resultados ===")
        print(f"Cateto faltante (a): {a:.2f}")
        print(f"Área de los triángulos: {area_triangulos:.2f}")
        print(f"Área de la semicircunferencia: {area_semicirculo:.2f}")
        print(f"👉 Área total de la figura: {area_total:.2f}\n")

        # Salir del bucle si todo salió bien
        break

    except ValueError:
        print("❌ Error: debe ingresar solo números.\n")