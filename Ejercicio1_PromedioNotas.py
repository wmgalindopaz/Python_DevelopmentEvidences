"""Ejercicio sobre Promedio de Calificaciones"""

print("=== Cálculo del promedio de calificaciones ===\n")

# --- Función para leer una nota válida ---
def leer_nota(numero):
    while True:
        try:
            entrada = input(f"Ingrese la calificación {numero} (0.0 a 5.0, máx. 2 decimales): ")
            nota = float(entrada)

            # Validar rango
            if not (0.0 <= nota <= 5.0):
                print("⚠️ Error: la calificación debe estar entre 0.0 y 5.0.")
                continue

            # Validar número de decimales
            partes = entrada.split(".")
            if len(partes) == 2 and len(partes[1]) > 2:
                print("⚠️ Error: la calificación no puede tener más de dos decimales.")
                continue

            return nota  # Valor válido

        except ValueError:
            print("⚠️ Error: debe ingresar un número válido (use punto decimal si es necesario).")

# --- Lectura de las 4 calificaciones ---
C1 = leer_nota(1)
C2 = leer_nota(2)
C3 = leer_nota(3)
C4 = leer_nota(4)

# --- Proceso ---
S = C1 + C2 + C3 + C4
P = S / 4

# --- Resultados ---
print("\n=== Resultados ===")
print(f"Suma de calificaciones: {S:.2f}")
print(f"Promedio final: {P:.2f}")