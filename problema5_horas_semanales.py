"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Karen Andrea Ruiz Torres

Problema 5: Control de horas trabajadas por un equipo durante la semana.
Se registra en una matriz el nombre de cada recurso y las horas trabajadas
de lunes a viernes. Se calcula el total semanal por persona y se clasifica
su jornada laboral.
"""

# Constante: umbral de horas semanales a partir del cual hay sobretiempo
LIMITE_HORAS = 40


def crear_matriz():
    """Crea la matriz con 4 recursos.
    Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    matriz = [
        ["Carlos", 8, 9, 8, 10, 8],   # 43 horas -> Sobretiempo
        ["Laura", 8, 8, 8, 8, 8],     # 40 horas -> Horario estándar
        ["Andrés", 7, 8, 6, 8, 7],    # 36 horas -> Horario estándar
        ["Marta", 9, 10, 9, 8, 9],    # 45 horas -> Sobretiempo
    ]
    return matriz


def calcular_total_semanal(fila):
    """Suma las horas de lunes a viernes de un recurso (posiciones 1 a 5)."""
    total = 0
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales."""
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_horas(matriz):
    """Función principal: recorre la matriz, calcula el total semanal de cada
    recurso, lo clasifica y muestra el resultado."""
    print("=" * 60)
    print("REPORTE DE HORAS SEMANALES")
    print("=" * 60)
    print(f"{'Recurso':<12}{'Total horas':<15}{'Clasificación'}")
    print("-" * 60)

    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_semanal(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<12}{total:<15}{clasificacion}")

    print("=" * 60)


def main():
    matriz = crear_matriz()
    procesar_horas(matriz)


main()
