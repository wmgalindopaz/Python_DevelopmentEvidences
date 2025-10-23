"""Ejercicio sobre Empresa Constructora"""

print("=== Cálculo del área de un terreno con forma A ===\n")

# --- Entradas ---
A = float(input("Ingrese la altura total del terreno (A): "))
B = float(input("Ingrese la base del terreno (B): "))
C = float(input("Ingrese la altura del rectángulo (C): "))

# --- Procesos ---
AT = (B * (A - C)) / 2    # Área del triángulo
AR = B * C                # Área del rectángulo
Area = AT + AR            # Área total

# --- Salidas ---
print("\n=== Resultados ===")
print(f"Área del triángulo: {AT:.2f}")
print(f"Área del rectángulo: {AR:.2f}")
print(f"Área total del terreno: {Area:.2f}")