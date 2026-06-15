class Mascota:
    """
    Clase que representa una entidad Mascota mediante la abstracción 
    de sus características esenciales y comportamientos básicos.
    """
    
    def __init__(self, nombre, especie, edad):
        """
        Método constructor que inicializa los atributos del objeto.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """
        Método encargado de imprimir el estado actual de los atributos del objeto.
        """
        print("\n----------------------------------------")
        print(f" FICHA TÉCNICA ANIMAL: {self.nombre.upper()}")
        print("----------------------------------------")
        print(f" Especie : {self.especie}")
        print(f" Edad    : {self.edad} años")
        print("----------------------------------------")

    def hacer_sonido(self):
        """
        Método que simula una acción genérica de la mascota según su especie.
        """
        especie_baja = self.especie.lower()
        if "perro" in especie_baja:
            print(f"🐾 {self.nombre} dice: ¡Guau! ¡Guau!")
        elif "gato" in especie_baja:
            print(f"🐾 {self.nombre} dice: ¡Miau! ¡Miau!")
        else:
            print(f"🐾 {self.nombre} emite un sonido característico de su especie.")