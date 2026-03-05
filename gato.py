#DIEGO LIPA
from animal import Animal


class Gato(Animal):

    peso = None
    __cantidad_patas = None

    #Sobre escribir el Contructor
    def __init__(self, nombre, edad, especie, color, peso):
        super().__init__(nombre, edad, especie, color)
        self.peso = peso

    #gets sets = get => obtener  y set => insertar
    
    def get_cantidad_patas(self):
        return self.__cantidad_patas

    def set_cantidad_patas(self, cantidad_patas):
        self.__cantidad_patas = cantidad_patas


    def maullar(self):
        print(f" El gatito de nombre {self.nombre} de edad {self.edad} de color {self.color} y peso {self.peso} esta maullando 😼😼😼  ")


    def mostrar_catidad_patas(self):
        print(f"la catidad de patas es {self.__cantidad_patas}")
    


