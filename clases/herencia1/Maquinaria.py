class Maquinaria(object):

    def __init__(self, nombre, identificador, peso, estado):
        self.nombre = nombre
        self.identificador = identificador
        self.peso = peso
        self.estado = estado

    def __str__(self):
        return self.nombre + " " + self.identificador + " " + str(self.peso) + "kg " + self.estado

    def iniciar(self):
        print(self.nombre + " iniciando operaciones")

    def detener(self):
        print(self.nombre + " deteniendo motor")