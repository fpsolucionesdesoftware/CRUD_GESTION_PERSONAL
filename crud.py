# ==============================================================================
# SOFTWARE DE GESTIÓN DE PERSONAL - MOVIMIENTO JUNTOS
# Desarrollado por: FELIPE PABON PINILLOS
# ==============================================================================

# Simulamos nuestra base de datos de usuarios de seguridad (Diccionario anidado)
usuarios_bd = {
    "admin": {"contrasena": "coda2026", "rol": "administrador"}
}

# Declaramos nuestras tres listas principales para almacenar colaboradores
personal_activo = []
personal_inactivo = []
personal_archivo = []


# ==============================================================================
# FUNCIÓN DEL CRUD DE COLABORADORES (ÁREA PRIVADA)
# ==============================================================================
# ✅ MEJORA: Ahora recibe quién inició sesión y qué rol tiene para personalizar el área
def base_datos_juntos(usuario_logueado, rol_logueado):
    while True:
        # Desplegamos el menú de opciones para el usuario dentro de la BD
        print(f"\n==================================================")
        print(f" 📂 BASE DE DATOS - MOVIMIENTO JUNTOS")
        print(f" Sesión: {usuario_logueado.upper()} ({rol_logueado.upper()})")
        print(f"==================================================")
        print("1. Agregar colaborador")
        print("2. Modificar información de colaborador")
        print("3. Eliminar colaborador")
        print("4. Cerrar sesión (Volver al Gestor de Seguridad)")
        print("-" * 50)

        # Preguntamos por medio de input la opción a elegir por el usuario
        try:
            eleccion_usuario = int(input("Por favor ingresa la opción que deseas realizar: "))
        except ValueError:
            print("⚠️ Error: Por favor ingresa un número válido del menú.")
            continue

        # ==========================================
        # OPCIÓN 1: AGREGAR COLABORADOR
        # ==========================================
        if eleccion_usuario == 1:
            print("\n=== AGREGAR COLABORADOR ===")

            # Solicitamos toda la información del colaborador limpiando espacios
            nombre_colaborador = input("Por favor ingresa los nombres del colaborador: ").strip()
            apellido_colaborador = input("Por favor ingresa los apellidos del colaborador: ").strip()
            telefono_colaborador = input("Por favor ingresa el teléfono: ").strip()
            direccion = input("Por favor ingresa la dirección: ").strip()
            estado = input("¿Laborando actualmente? (activo/inactivo): ").strip().lower()
            lugar_trabajo = input("Por favor ingresa el lugar de trabajo: ").strip()
            cargo_colaborador = input("Por favor ingresa el cargo del colaborador: ").strip()

            # Creamos una "ficha técnica" del colaborador con formato clave:valor
            colaborador = {
                "nombre": nombre_colaborador,
                "apellido": apellido_colaborador,
                "telefono": telefono_colaborador,
                "direccion": direccion,
                "estado": estado,
                "lugar_trabajo": lugar_trabajo,
                "cargo_colaborador": cargo_colaborador
            }

            # Evaluamos el estado para guardarlo en la lista que corresponde
            if estado == "activo":
                personal_activo.append(colaborador)
                print(
                    f"\n✅ ¡{nombre_colaborador} {apellido_colaborador} ha sido registrado con éxito en la lista de PERSONAL ACTIVO!")
            else:
                personal_inactivo.append(colaborador)
                print(
                    f"\n✅ ¡{nombre_colaborador} {apellido_colaborador} ha sido registrado con éxito en la lista de PERSONAL INACTIVO!")

        # ==========================================
        # OPCIÓN 2: MODIFICAR COLABORADOR
        # ==========================================
        elif eleccion_usuario == 2:
            print("\n=== MODIFICAR COLABORADOR ===")
            colaborador_modificar = input("Por favor ingresa el nombre del colaborador a modificar: ").strip().lower()
            encontrado = False

            # 1. BUSCAMOS EN LA LISTA DE ACTIVOS
            for c in personal_activo:
                if colaborador_modificar in c["nombre"].lower():
                    encontrado = True
                    print(f"\n🔍 Colaborador encontrado en ACTIVOS:")
                    print(f"📍 Nombre actual: {c['nombre']} {c['apellido']}")
                    print(f"📞 Teléfono: {c['telefono']} | 🏠 Dirección: {c['direccion']}")
                    print(f"💼 Lugar de Trabajo: {c['lugar_trabajo']} | 🏷️ Cargo: {c['cargo_colaborador']}")
                    print("\n--- Ingresa los nuevos datos (Presiona ENTER para mantener el dato actual) ---")

                    c["nombre"] = input(f"Nuevo Nombre [{c['nombre']}]: ").strip() or c["nombre"]
                    c["apellido"] = input(f"Nuevo Apellido [{c['apellido']}]: ").strip() or c["apellido"]
                    c["telefono"] = input(f"Nuevo Teléfono [{c['telefono']}]: ").strip() or c["telefono"]
                    c["direccion"] = input(f"Nueva Dirección [{c['direccion']}]: ").strip() or c["direccion"]
                    c["lugar_trabajo"] = input(f"Nuevo Lugar de Trabajo [{c['lugar_trabajo']}]: ").strip() or c[
                        "lugar_trabajo"]
                    c["cargo_colaborador"] = input(f"Nuevo Cargo [{c['cargo_colaborador']}]: ").strip() or c[
                        "cargo_colaborador"]

                    nuevo_estado = input(f"¿Estado actual? (activo/inactivo) [{c['estado']}]: ").strip().lower() or c[
                        "estado"]

                    # Si el estado cambió, gestionamos el traslado entre listas
                    if nuevo_estado != c["estado"]:
                        c["estado"] = nuevo_estado  # Actualizamos el estado en su ficha
                        if nuevo_estado == "inactivo":
                            personal_activo.remove(c)  # Lo sacamos de activos
                            personal_inactivo.append(c)  # Lo metemos a inactivos
                            print(
                                f"\n⚠️ Nota: El colaborador {c['nombre']} {c['apellido']} ha sido trasladado a la lista de INACTIVOS.")

                    print(f"\n✅ ¡Información de {c['nombre']} {c['apellido']} modificada con éxito!")
                    break  # Salimos del bucle 'for'

            # 2. SI NO SE ENCONTRÓ EN ACTIVOS, BUSCAMOS EN INACTIVOS
            if not encontrado:
                for c in personal_inactivo:
                    if colaborador_modificar in c["nombre"].lower():
                        encontrado = True
                        print(f"\n🔍 Colaborador encontrado en INACTIVOS:")
                        print(f"📍 Nombre actual: {c['nombre']} {c['apellido']}")
                        print(f"📞 Teléfono: {c['telefono']} | 🏠 Dirección: {c['direccion']}")
                        print(f"💼 Lugar de Trabajo: {c['lugar_trabajo']} | 🏷️ Cargo: {c['cargo_colaborador']}")
                        print("\n--- Ingresa los nuevos datos (Presiona ENTER para mantener el dato actual) ---")

                        c["nombre"] = input(f"Nuevo Nombre [{c['nombre']}]: ").strip() or c["nombre"]
                        c["apellido"] = input(f"Nuevo Apellido [{c['apellido']}]: ").strip() or c["apellido"]
                        c["telefono"] = input(f"Nuevo Teléfono [{c['telefono']}]: ").strip() or c["telefono"]
                        c["direccion"] = input(f"Nueva Dirección [{c['direccion']}]: ").strip() or c["direccion"]
                        c["lugar_trabajo"] = input(f"Nuevo Lugar de Trabajo [{c['lugar_trabajo']}]: ").strip() or c[
                            "lugar_trabajo"]
                        c["cargo_colaborador"] = input(f"Nuevo Cargo [{c['cargo_colaborador']}]: ").strip() or c[
                            "cargo_colaborador"]

                        nuevo_estado = input(f"¿Estado actual? (activo/inactivo) [{c['estado']}]: ").strip().lower() or \
                                       c["estado"]

                        # Si el estado cambió, gestionamos el traslado entre listas
                        if nuevo_estado != c["estado"]:
                            c["estado"] = nuevo_estado
                            if nuevo_estado == "activo":
                                personal_inactivo.remove(c)
                                personal_activo.append(c)
                                print(
                                    f"\n⚠️ Nota: El colaborador {c['nombre']} {c['apellido']} ha sido trasladado a la lista de ACTIVOS.")

                        print(f"\n✅ ¡Información de {c['nombre']} {c['apellido']} modificada con éxito!")
                        break  # Salimos del bucle 'for'

            # 3. SI NO SE ENCONTRÓ EN NINGUNA LISTA
            if not encontrado:
                print(f"\n❌ No se encontró ningún colaborador con el nombre '{colaborador_modificar}'.")

        # ==========================================
        # OPCIÓN 3: ELIMINAR COLABORADOR
        # ==========================================
        elif eleccion_usuario == 3:
            print("\n=== ELIMINAR COLABORADOR ===")
            colaborador_eliminar = input(
                "Por favor ingresa el nombre del colaborador que deseas eliminar: ").strip().lower()
            encontrado = False

            # Buscaremos primero en activos
            for c in personal_activo:
                if colaborador_eliminar in c["nombre"].lower():
                    encontrado = True
                    print(f"\n⚠️ ¿Estás seguro de que deseas eliminar a {c['nombre']} {c['apellido']} de ACTIVOS?")
                    confirmacion = input("Escribe 'si' para confirmar la eliminación: ").strip().lower()
                    if confirmacion == "si":
                        personal_activo.remove(c)
                        print(f"🗑️ El colaborador {c['nombre']} {c['apellido']} ha sido eliminado del sistema.")
                    else:
                        print("❌ Eliminación cancelada.")
                    break

            # Si no estaba en activos, buscamos en inactivos
            if not encontrado:
                for c in personal_inactivo:
                    if colaborador_eliminar in c["nombre"].lower():
                        encontrado = True
                        print(
                            f"\n⚠️ ¿Estás seguro de que deseas eliminar a {c['nombre']} {c['apellido']} de INACTIVOS?")
                        confirmacion = input("Escribe 'si' para confirmar la eliminación: ").strip().lower()
                        if confirmacion == "si":
                            personal_inactivo.remove(c)
                            print(f"🗑️ El colaborador {c['nombre']} {c['apellido']} ha sido eliminado del sistema.")
                        else:
                            print("❌ Eliminación cancelada.")
                        break

            if not encontrado:
                print(f"\n❌ No se encontró ningún colaborador con el nombre '{colaborador_eliminar}'.")

        # ==========================================
        # OPCIÓN 4: CERRAR SESIÓN
        # ==========================================
        elif eleccion_usuario == 4:
            print(f"\n🔑 Cerrando sesión de {usuario_logueado}. Volviendo al sistema de seguridad...")
            break  # Usamos break para salir de esta función y regresar al flujo de seguridad


# ==============================================
# FUNCIÓN DEL GESTOR DE SEGURIDAD (PUERTA DE ENTRADA)
# ==============================================
def sistema_seguridad():
    # Aviso de bienvenida al software general
    print("==== BIENVENIDO AL SOFTWARE DE GESTIÓN DE PERSONAL ====")
    print("               ==== MOVIMIENTO JUNTOS ====")
    print("=" * 120)

    # Solicitamos el nombre del operador inicial
    nombre_operador = input("Por favor indica tu nombre para el registro de auditoría: ").strip()
    print(f"\nBienvenido {nombre_operador}. Por favor, gestiona el acceso del sistema:")

    while True:
        print("\n" + "=" * 50)
        print("🛡️ GESTOR DE ACCESO Y SEGURIDAD 🛡️")
        print("=" * 50)
        print("1. Iniciar sesión (Entrar a la BD privada)")
        print("2. Registrar nuevo usuario de seguridad")
        print("3. Modificar contraseña de usuario")
        print("4. Eliminar usuario de seguridad")
        print("5. Salir completamente del sistema")
        print("=" * 50)

        try:
            opcion = int(input("Selecciona una opción (1/5): "))
        except ValueError:
            print("❌ Error: Solo se permiten números.")
            continue

        if opcion == 1:
            print("\n== INICIAR SESIÓN ==")
            usuario = input("Usuario: ").strip().lower()
            contrasena = input("Contraseña: ")

            # Usamos .get() de forma segura tal como lo creaste
            datos_usuario = usuarios_bd.get(usuario)

            if datos_usuario and datos_usuario["contrasena"] == contrasena:
                print(f"\n✅ Acceso concedido. Bienvenido {usuario} ({datos_usuario['rol']}).")

                # --- AQUÍ SE CONECTA CON TU CRUD ---
                # Ejecutamos la base de datos pasándole el usuario y rol actuales
                base_datos_juntos(usuario, datos_usuario['rol'])
            else:
                print("❌ Credenciales incorrectas o usuario no encontrado.")

        elif opcion == 2:
            print("\n== REGISTRAR NUEVO USUARIO ===")
            nuevo_usuario = input("Ingresa el nuevo nombre de usuario: ").strip().lower()

            if nuevo_usuario in usuarios_bd:
                print("⚠️ Este usuario ya existe en el sistema.")
            else:
                nueva_contrasena = input("Asigna una contraseña: ")
                nuevo_rol = input("Asigna un rol (ej. asistente, medico, admin): ").strip().lower()

                # Actualización de diccionarios de forma limpia
                usuarios_bd.update({
                    nuevo_usuario: {"contrasena": nueva_contrasena, "rol": nuevo_rol}
                })
                print(f"✅ Usuario '{nuevo_usuario}' creado exitosamente.")

        elif opcion == 3:
            print("\n== MODIFICAR CONTRASEÑA ==")
            usuario_mod = input("Ingresa el usuario a modificar: ").strip().lower()

            if usuario_mod in usuarios_bd:
                pass_actual = input("Ingresa la contraseña actual por seguridad: ")

                if usuarios_bd[usuario_mod]["contrasena"] == pass_actual:
                    nueva_pass = input("Ingresa la NUEVA contraseña: ")
                    usuarios_bd[usuario_mod]["contrasena"] = nueva_pass
                    print("✅ Contraseña actualizada correctamente.")
                else:
                    print("❌ Contraseña actual incorrecta. Operación cancelada.")
            else:
                print("❌ El usuario no existe en la base de datos.")

        elif opcion == 4:
            print("\n== ELIMINAR USUARIO ==")
            usuario_eliminar = input("Ingresa el usuario que deseas eliminar: ").strip().lower()

            # Evitar el borrado accidental del admin principal
            if usuario_eliminar == "admin":
                print("⛔ Acción denegada. No puedes eliminar al administrador principal del sistema.")
            elif usuario_eliminar in usuarios_bd:
                confirmacion = input(f"¿Estás seguro de eliminar a '{usuario_eliminar}'? (si/no): ").strip().lower()
                if confirmacion == "si":
                    usuarios_bd.pop(usuario_eliminar)
                    print(f"🗑️ Usuario '{usuario_eliminar}' eliminado definitivamente.")
                else:
                    print("Operación cancelada.")
            else:
                print("❌ Usuario no encontrado.")

        elif opcion == 5:
            print(f"\n👋 Cerrando protocolos de seguridad. ¡Hasta pronto {nombre_operador}!")
            # Imprimimos el estado final de las listas de colaboradores al salir por completo
            print("\n--- ESTADO FINAL DE LAS LISTAS EN MEMORIA ---")
            print("Activos:", personal_activo)
            print("Inactivos:", personal_inactivo)
            break

        else:
            print("⚠️ Opción fuera de rango. Selecciona del 1 al 5.")


# ==============================================================================
# EJECUCIÓN INICIAL DEL SOFTWARE
# ==============================================================================
# El programa arranca siempre pidiendo el inicio de sesión
sistema_seguridad()