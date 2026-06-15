def capturar_datos_mascota():
     
    print("--- REGISTRO DE NUEVA MASCOTA ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (ej. Perro, Gato): ").strip()
    edad = input("Ingrese la edad de la mascota: ").strip()
    return nombre, especie, edad


def desplegar_perfil_mascota(nombre, especie, edad):
    
    print("\n========================================")
    print("          EXPEDIENTE DE LA MASCOTA      ")
    print("========================================")
    print(f" Nombre    : {nombre}")
    print(f" Especie   : {especie}")
    print(f" Edad      : {edad} años")
    print("========================================\n")


# --- Flujo Principal de Ejecución ---
if __name__ == "__main__":
    # Se obtienen los datos mediante la función de registro
    nom, esp, ed = capturar_datos_mascota()
    
    # Se pasa la información recopilada a la función de visualización
    desplegar_perfil_mascota(nom, esp, ed)
    