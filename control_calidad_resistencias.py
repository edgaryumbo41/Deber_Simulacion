import random

def control_calidad_resistencias():
    print("=== CONTROL DE CALIDAD - RESISTENCIAS ===")
    
    # Generar 10 valores aleatorios de resistencias
    resistencias = []
    aceptables = 0
    defectuosas = 0
    
    for i in range(1, 11):
        # Generar valor aleatorio entre 85 y 115 ohmios
        valor = round(random.uniform(85, 115), 2)
        resistencias.append(valor)
        
        # Evaluar si está en rango aceptable (95-105 Ω)
        if 95 <= valor <= 105:
            estado = "ACEPTABLE"
            aceptables += 1
        else:
            estado = "DEFECTUOSA"
            defectuosas += 1
        
        print(f"Resistencia #{i}: {valor}Ω - {estado}")
    
    # Mostrar estadísticas
    porcentaje_calidad = (aceptables / 10) * 100
    print(f"\n--- REPORTE FINAL ---")
    print(f"Aceptables: {aceptables}/10 ({porcentaje_calidad}%)")
    print(f"Defectuosas: {defectuosas}/10")
    
    if porcentaje_calidad >= 80:
        print("✅ Lote APROBADO")
    else:
        print("❌ Lote RECHAZADO")

# Ejecutar simulación
control_calidad_resistencias()