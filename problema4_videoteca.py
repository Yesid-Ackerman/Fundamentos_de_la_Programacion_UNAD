
def contar_titulos_destacados(matriz_catalogo, umbral_calificacion, ano_limite):

    contador = 0
    
    for titulo in matriz_catalogo:
        ano_lanzamiento = titulo[1]
        calificacion = titulo[2]

        if calificacion >= umbral_calificacion and ano_lanzamiento >= ano_limite:
            contador += 1
            
    return contador


def mostrar_catalogo(matriz_catalogo):
    print("\n--- CATÁLOGO DE LA VIDEOTECA DIGITAL ---")
    print(f"{'TÍTULO':<28} | {'AÑO':<6} | {'CALIF.':<6} | {'GÉNERO'}")
    print("-" * 62)
    for fila in matriz_catalogo:
        print(f"{fila[0]:<28} | {fila[1]:<6} | {fila[2]:<6} | {fila[3]}")
    print("-" * 62)


def main():
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Intensamente 2", 2024, 7.9, "Animación"],
        ["John Wick 4", 2023, 7.7, "Acción"],
        ["Gladiador II", 2024, 7.2, "Acción"]
    ]

    mostrar_catalogo(catalogo_videoteca)

    print("\nIngrese los criterios de búsqueda:")
    try:
        umbral_calificacion = float(input("Calificación mínima (1.0 a 10.0): "))
        ano_limite = int(input("Año de lanzamiento mínimo (ej. 2023): "))
    except ValueError:
        print("\n[Aviso] Entrada no válida. Se usarán valores por defecto (Calificación >= 8.0, Año >= 2023).")
        umbral_calificacion = 8.0
        ano_limite = 2023
        
    total_titulos = contar_titulos_destacados(catalogo_videoteca, umbral_calificacion, ano_limite)

    print("\n--- RESULTADO DE LA EVALUACIÓN ---")
    print(f"Criterios aplicados: Calificación >= {umbral_calificacion} y Año >= {ano_limite}")
    print(f"Número total de títulos que cumplen con ambos criterios: {total_titulos}")


if __name__ == "__main__":
    main()