#DIEGO LIPA
from perro import Perro
from gato import Gato


def principal():
    print("============================================")
    print("Diego Lipa")
    print("PROGRAMACIÓN ORIENTADA A OBJETOS 🐝")
    print("============================================")
    
    perrito = Perro("Firulais",1,"Chusco","Negro")
    print(perrito.nombre)
    print(perrito.edad)
    perrito.comer()

    perrito2 = Perro("Peque",6,"Pequeñito", "Marón")
    print(perrito2.nombre)
    perrito2.comer()
    perrito2.dormir()


    gatito = Gato("Michi", 3, "Angora", "Blnaco", 3)
    gatito.maullar()
    gatito.set_cantidad_patas(4)
    gatito.mostrar_catidad_patas()



principal()