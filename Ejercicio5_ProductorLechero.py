"""Ejercicio sobre Productor Lechero"""

print("=== Cálculo del pago al productor de leche ===\n")

# Entradas
litros = float(input("Ingrese la cantidad de leche producida en litros: "))
precio_galon = float(input("Ingrese el precio por galón: "))

# Proceso
galones = litros / 3.785
pago = galones * precio_galon

# Salidas
print("\n=== Resultados ===")
print(f"Galones producidos: {galones:.2f}")
print(f"Pago total recibido: ${pago:.2f}")