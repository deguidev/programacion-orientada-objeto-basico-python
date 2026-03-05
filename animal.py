#DIEGO LIPA
class Animal:
    #Atributos = Variables
    #Constructor
    #Métodos

    #Declarando Atributos = Propiedades = Varaibles
    nombre = None 
    edad = None
    especie = None
    color = None

    #Constructor
    def __init__(self, nombre, edad, especie, color):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.color = color

    #Crear Métodos
    def comer(self):
        print("Estoy Cominedo")

    def hacer_sonido(self):
        print("estoy haciendo un sonido")

    def dormir(self):
        print("Estoy Durminedo 💤💤💤")