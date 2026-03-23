from clases.herencia2.pavimentadora import Pavimentadora
from clases.herencia2.rodillocompactador import RodilloCompactador

def main():
    
    pv = Pavimentadora("Pavimentadora", "MV001", 15000, "Activa", 3.5)
    rd = RodilloCompactador("Rodillo", "MV002", 8000, "Inactiva", "Vibratorio")


    print("--- Maquinaria: " + pv.nombre + " ---")
    print(pv)
    pv.iniciar()
    pv.pavimentar()
    pv.detener()

    print("\n--- Maquinaria: " + rd.nombre + " ---")
    print(rd)
    rd.compactar()

if __name__ == "__main__":
    main()

