Simulación de Control de Calidad en Fábrica
Problema Real
Una fábrica de resistencias eléctricas necesita evaluar la calidad de su producción diaria. Las resistencias deben estar entre 95Ω y 105Ω para ser aceptables.
Objetivo: Crear un simulador que genere 10 valores aleatorios de resistencias y evalúe la calidad del lote producido.

Proceso del Código:
Paso 1: Inicialización
resistencias = []
aceptables = 0
defectuosas = 0
Se crean variables para almacenar datos y contadores

Paso 2: Generación y Evaluación
for i in range(1, 11):
    valor = round(random.uniform(85, 115), 2)
    random.uniform(85, 115): Genera un número decimal aleatorio entre 85 y 115
round(..., 2): Redondea a 2 decimales para simular precisión de instrumentos reales
Bucle 10 veces: Simula la medición de 10 resistencias

Paso 3: Clasificación
if 95 <= valor <= 105:
    estado = "ACEPTABLE"
    aceptables += 1
else:
    estado = "DEFECTUOSA" 
    defectuosas += 1
    Condición: Si el valor está entre 95-105Ω, es aceptable
Contadores: Se incrementan según la clasificación

Paso 4: Reporte Final
porcentaje_calidad = (aceptables / 10) * 100
Calcula el porcentaje de productos de calidad del lote

Resultados Típicos:

Entrada: 10 números aleatorios entre 85-115Ω
Salida: Clasificación, estadísticas y decisión del lote
Variabilidad: Cada ejecución produce resultados diferentes

El código simula perfectamente cómo la industria usa números aleatorios para representar la variabilidad natural en procesos de manufactura y tomar decisiones automatizadas basadas en criterios de calidad.
