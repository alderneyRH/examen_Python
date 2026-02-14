def login(gestores):

    intentos = 0
    max_intentos = 3
      
    print("=" * 50)
    print("SISTEMA DE LOGIN - MEDELLÍN RECICLA")
    print("=" * 50) 

    while intentos < max_intentos:
        print(f"\nIntento {intentos + 1} de {max_intentos}")
        
        correo_ingresado = input("Correo: ")
        password_ingresado = input("Contraseña: ")
        
        gestor_encontrado = None
        
        for gestor in gestores:
            if gestor["correo"] == correo_ingresado and gestor["password"] == password_ingresado:
                gestor_encontrado = gestor
                break  
        
        if gestor_encontrado:
            print("\n✓ Login exitoso!")
            print(f"Bienvenido/a: {gestor_encontrado['nombre']}")
            print(f"Empresa: {gestor_encontrado['empresa']}")
            print(f"Rol: {gestor_encontrado['rol']}")
            return gestor_encontrado
        else:
            intentos += 1
            intentos_restantes = max_intentos - intentos
            
            if intentos_restantes > 0:
                print(f"\n✗ Credenciales incorrectas. Te quedan {intentos_restantes} intento(s).")
            else:
                print("\n✗ Acceso bloqueado. Has agotado tus intentos.")
                return None