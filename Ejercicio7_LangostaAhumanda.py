"""Ejercicio Restaurante Langostas Ahumadas"""

print("=== La Langosta Ahumada ===\n")

# Entrada
num_personas = int(input("Ingrese el número de personas: "))

# Proceso
if num_personas <= 200:
    costo = 95
elif num_personas <= 300:
    costo = 85
else:
    costo = 75

total = num_personas * costo

# Salida
print("\n=== Presupuesto del evento ===")
print(f"Costo por platillo: ${costo:.2f}")
print(f"Presupuesto total: ${total:.2f}")