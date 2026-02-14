def registrar_mediciones():
   
    recolecciones = {
        "PET": [],
        "CARTON": [],
        "VIDRIO": [],
        "METAL": []
    }
    
    print("\n" + "=" * 60)
    print("REGISTRO DE RECOLECCIONES - MEDELLÍN RECICLA")
    print("=" * 60)
    print("Por favor registra 20 mediciones (en kg) para cada material.")
    print("=" * 60)
    
  
    for material in recolecciones.keys():
        print(f"\n--- MATERIAL: {material} ---")
        
      
        for i in range(20):
            while True:  
                try:
                   
                    medicion = float(input(f"  Medición {i+1}/20 (kg): "))
                    
                    
                    if medicion < 0:
                        print("  ⚠ El peso no puede ser negativo. Intenta de nuevo.")
                        continue
                    
                   
                    recolecciones[material].append(medicion)
                    break  
                    
                except ValueError:
                    print("  ⚠ Debes ingresar un número válido. Intenta de nuevo.")
    
    print("\n✓ Todas las mediciones han sido registradas exitosamente.")
    return recolecciones


def resumen_mediciones(recolecciones):

    print("\n" + "=" * 60)
    print("RESUMEN DE MEDICIONES REGISTRADAS")
    print("=" * 60)
    
    for material, mediciones in recolecciones.items():
        print(f"\n{material}: {len(mediciones)} mediciones")
        print(f"  Primeras 5 mediciones: {mediciones[:5]}")
        print(f"  Últimas 5 mediciones: {mediciones[-5:]}")


def calcular_promedio_material(mediciones):
    if len(mediciones) == 0:
        return 0
    
    total = sum(mediciones)
    promedio = total / len(mediciones)
    return promedio


def clasificar_material(promedio):
    if promedio < 8:
        return "Bajo (hay que mejorar cultura/flujo)"
    elif promedio <= 15:
        return "Estable"
    else:
        return "Alto (excelente... o están reciclando hasta la paciencia)"


def clasificar_global(promedio_global):
    if promedio_global < 10:
        return "Alerta"
    elif promedio_global < 15:
        return "Operación normal"
    else:
        return "Jornada sobresaliente"


def calcular_promedios_y_clasificar(recolecciones):
    print("\n" + "=" * 60)
    print("CÁLCULO DE PROMEDIOS Y CLASIFICACIÓN")
    print("=" * 60)
    
    
    promedios_materiales = {}
    
    suma_promedios = 0
    

    print("\n--- PROMEDIOS POR MATERIAL ---")
    for material, mediciones in recolecciones.items():
        
        promedio = calcular_promedio_material(mediciones)
        
        
        clasificacion = clasificar_material(promedio)
        
     
        promedios_materiales[material] = promedio
        
     
        suma_promedios += promedio
        
     
        print(f"\n{material}:")
        print(f"  • Promedio: {promedio:.2f} kg")
        print(f"  • Clasificación: {clasificacion}")
    

    promedio_global = suma_promedios / len(promedios_materiales)
    
    
    clasificacion_global = clasificar_global(promedio_global)
    
   
    print("\n" + "-" * 60)
    print("--- RESULTADO GLOBAL ---")
    print(f"  • Promedio global: {promedio_global:.2f} kg")
    print(f"  • Clasificación: {clasificacion_global}")
    print("=" * 60)
    
   
    return {
        "promedios_materiales": promedios_materiales,
        "promedio_global": promedio_global,
        "clasificacion_global": clasificacion_global
    }