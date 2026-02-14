from data_managers import Gestores
from login import login
from harvest import registrar_mediciones, resumen_mediciones, calcular_promedios_y_clasificar


gestor_logueado = login(Gestores)

if gestor_logueado:
    print("\n¡Acceso concedido al sistema de recolecciones!")   
   
    recolecciones = registrar_mediciones()
    
    resumen_mediciones(recolecciones)
    
    resultados = calcular_promedios_y_clasificar(recolecciones)
    
    print("\n✓ Proceso completado exitosamente.")
else:
    print("\nNo se pudo acceder al sistema.")