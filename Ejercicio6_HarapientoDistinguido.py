"""Ejercicio sobre Almacenes de Ropa"""

print("=== Almacenes 'El Harapiento Distinguido' ===\n")

# --- Entrada de datos ---
precio = float(input("Ingrese el precio del traje: "))

# --- Proceso ---
if precio > 2500:
    porcentaje = 0.15
else:
    porcentaje = 0.08

# Cálculo del descuento y precio final
descuento = precio * porcentaje
precio_final = precio - descuento

# --- Salida ---
print("\n=== Resultados ===")
print(f"Porcentaje de descuento: {porcentaje * 100:.0f}%")
print(f"Valor del descuento: ${descuento:.2f}")
print(f"Precio final a pagar: ${precio_final:.2f}")