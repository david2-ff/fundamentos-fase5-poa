# ==============================================================================
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
#
# Problema Seleccionado: Problema 5 - Horas Trabajadas
# Descripción: Calcula la suma total de horas semanales por recurso y clasifica
#              su jornada laboral en "Sobretiempo" o "Horario estándar".
# ==============================================================================

def clasificar_jornada(total_horas):
    """
    Determina la clasificación de la jornada según el total de horas semanales.
    
    Parámetros:
        total_horas (int/float): Suma de horas trabajadas en la semana.
        
    Retorna:
        str: "Sobretiempo" si total_horas > 40, de lo contrario "Horario estándar".
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def calcular_total_horas(dias_horas):
    """
    Calcula la suma acumulada de horas trabajadas de lunes a viernes.
    
    Parámetros:
        dias_horas (list): Lista con las horas numéricas de cada día de la semana.
        
    Retorna:
        float/int: Suma total de las horas de la semana.
    """
    total = 0
    for horas in dias_horas:
        total += horas
    return total


def procesar_jornadas_recursos(matriz_recursos):
    """
    Recorre la matriz de recursos, calcula el acumulado semanal de horas 
    y genera la clasificación de la jornada laboral de cada persona.
    
    Parámetros:
        matriz_recursos (list of lists): Matriz de 4 recursos con estructura
        [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    print("=" * 65)
    print("        INFORME DE HORAS TRABAJADAS Y CLASIFICACIÓN LABORAL")
    print("=" * 65)
    print(f"{'Recurso':<20} | {'Horas Semanales':<18} | {'Clasificación':<15}")
    print("-" * 65)
    
    for fila in matriz_recursos:
        nombre = fila[0]
        horas_semana = fila[1:]  # Extrae las horas de Lunes a Viernes
        
        # Uso de funciones modulares
        total_horas = calcular_total_horas(horas_semana)
        clasificacion = clasificar_jornada(total_horas)
        
        print(f"{nombre:<20} | {total_horas:<18} | {clasificacion:<15}")
        
    print("=" * 65)


def main():
    """
    Función principal que inicializa los datos de la matriz y ejecuta la solución.
    Contiene una matriz con 4 recursos y las horas trabajadas de Lunes a Viernes.
    """
    # Matriz con 4 recursos y horas de Lunes a Viernes (formato: [Nombre, L, M, Mi, J, V])
    matriz_recursos = [
        ["Carlos Gómez", 8, 9, 8, 9, 9],    # Total: 43 hrs -> Sobretiempo
        ["Ana Martínez", 8, 8, 8, 8, 8],    # Total: 40 hrs -> Horario estándar
        ["Luis Rodríguez", 9, 9, 9, 9, 8],  # Total: 44 hrs -> Sobretiempo
        ["María López", 7, 8, 7, 8, 7]      # Total: 37 hrs -> Horario estándar
    ]
    
    # Ejecutar la función procesadora
    procesar_jornadas_recursos(matriz_recursos)


# Punto de entrada del programa
if __name__ == "__main__":
    main()