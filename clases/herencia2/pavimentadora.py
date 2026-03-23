from clases.herencia1.Maquinaria import Maquinaria

class Pavimentadora(Maquinaria):
    def __init__(self, nombre, identificador, peso, estado, anchoPavimentacion):
        super().__init__(nombre, identificador, peso, estado)
        self.anchoPavimentacion = anchoPavimentacion

    def __str__(self):
        return super().__str__() + " Ancho: " + str(self.anchoPavimentacion) + "m"

    def pavimentar(self):
        print("La máquina está pavimentando la carretera")
