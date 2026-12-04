# ---------------------------------------------------------------------
# Nombre del estudiante: Deiron Yesith Jimenez Mera
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# ---------------------------------------------------------------------

META_DIARIA = 150000.0
def registrar_ventas():
    print("--- REGISTRO DE VENTAS DIARIAS - TIENDA DE CAFÉ ---")
    try:
        # R1: Captura de ventas por jornada
        venta_manana = float(
            input("Ingrese el valor de las ventas de la mañana: $")
        )
        venta_tarde = float(
            input("Ingrese el valor de las ventas de la tarde: $")
        )
        venta_noche = float(
            input("Ingrese el valor de las ventas de la noche: $")
        )
        # Validación para evitar montos negativos
        if venta_manana < 0 or venta_tarde < 0 or venta_noche < 0:
            print("\nError: Los valores de venta no pueden ser negativos.")
            return
        # R2: Cálculo del total vendido en el día
        total_ventas = venta_manana + venta_tarde + venta_noche
        # R3: Presentación de resultados y evaluación de la meta
        print("\n--------------------------------------------------")
        print(f"Total vendido: ${total_ventas:,.2f}")
        if total_ventas >= META_DIARIA:
            print("Mensaje: Meta alcanzada")
        else:
            print("Mensaje: Meta no alcanzada")
        print("--------------------------------------------------")
    except ValueError:
        print("\nError: Por favor ingrese solo valores numéricos válidos.")
if __name__ == "__main__":
    registrar_ventas()