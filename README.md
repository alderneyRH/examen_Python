# Sistema de Control de Reciclaje - Medellín Recicla

## Descripción
Programa en Python que simula el control de reciclaje en empresas del Valle de Aburrá, gestionando usuarios, recolecciones y generando reportes con clasificación operativa.

## Características
- Sistema de login con validación (máximo 3 intentos)
- Registro de 80 mediciones de reciclaje (20 por material)
- Cálculo de promedios por material y global
- Clasificación automática del desempeño

## Estructura del proyecto
```
EXAMEN_PYTHON/
├── data_managers.py    # Datos de gestores ambientales
├── login.py            # Sistema de autenticación
├── harvest.py          # Funciones de recolección y análisis
├── main.py             # Programa principal
└── README.md           # Este archivo
```

## Materiales controlados
- PET
- Cartón
- Vidrio
- Metal

## Empresas participantes
- Bancolombia
- EPM
- Grupo Nutresa
- Postobón

## Uso
```bash
python main.py
```

### Credenciales de prueba:
- **Correo:** carlos.mendoza@bancolombia.com
- **Contraseña:** banco123

## Requisitos
- Python 3.x

## Autor
[Alderney Ramirez]

## Fecha
Febrero 2026