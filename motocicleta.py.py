# ==========================================
# NOMBRE: TAYRON JAVIER PARRAGA ZAMBRANO
# CARRERA: TECNOLOGÍA DE LA INFORMACIÓN
# TEMA: PROGRAMACIÓN ORIENTADA A OBJETOS
# EJERCICIO: CLASE Y OBJETOS EN PYTHON
# ==========================================



class Motocicleta:
    
    def __init__(self, marca, modelo, color, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    
    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)
        print("Velocidad:", self.velocidad, "km/h")

    
    def acelerar(self, cantidad):
        self.velocidad += cantidad
        print(self.marca, "aceleró a", self.velocidad, "km/h")

    
    def frenar(self):
        self.velocidad = 0
        print(self.marca, "se ha detenido.")


def main():
    
    moto1 = Motocicleta("DAYTONA", "DYGP1250", "Ploma", 100)
    moto2 = Motocicleta("TUNDRA", "HURRICANE250", "Naranja", 90)

    print("=== MOTOCICLETA 1 ===")
    moto1.mostrar_informacion()
    moto1.acelerar(35)
    moto1.frenar()

    print("\n=== MOTOCICLETA 2 ===")
    moto2.mostrar_informacion()
    moto2.acelerar(35)
    moto2.frenar()


if __name__ == "__main__":
    main()
