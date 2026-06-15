# Se importa la clase Mascota desde el módulo mascota.py
from mascota import Mascota

def ejecutar_sistema_poo():
    print("=== INICIALIZANDO MÓDULO DE GESTIÓN ANIMAL (POO) ===")
    
    # Creación e instanciación del primer objeto Mascota
    mascota1 = Mascota("Max", "Perro Labrador", 4)
    
    # Creación e instanciación del segundo objeto Mascota
    mascota2 = Mascota("Luna", "Gato Siamés", 2)
    
    # Invocación de los métodos para el objeto 1
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Invocación de los métodos para el objeto 2
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    print("\n=== PROCESO DE LOGS COMPLETADO EXITOSAMENTE ===")

if __name__ == "__main__":
    ejecutar_sistema_poo()