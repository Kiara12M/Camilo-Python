import random

class Persona:
    def __init__(self, nombre, apartamento, salario=None):
        self.__nombre = nombre
        self.__apartamento = apartamento
        self.__salario = salario
        self.__vacaciones=self.__generarVacaciones()


    @property   #getter
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def apartamento(self):
        return self:__apartamento
    @apartamento.setter
    def apartamento(self, apartamento):
        self.__apartamento = apartamento

    @property
    def vacaciones(self):
        return self.__vacaciones
    @vacaciones.setter
    def vacaciones(self, vacaciones):
        self.__vacaciones = self.__generarVacaciones(numeroDias)

    def cobrarBien(self):
        if self:__salario > 1500:
            print("cobro bien")
        else:
            print("cobro mal")

    @staticmethod #métdo estatico no usa propiedad de las clases
    def saludar():
        print("hola")

    @staticmethod
    def __generarVacaciones(numeroDias=11):
        vacaciones = []
        for i in range(numeroDias):
            vacaciones.append(random.randint(1,10))
        return vacaciones

        #para imprimir ver retornar los valores sin las {} nombre=kiara,salario=1220, departamento=progra
    def __str__(self):
        return f"nombre{self.__nombre},salario: {self.__salario},apartamento: {self.__apartamento}"


class empleado(Persona): #Es un hijo, hereda de "Persona" todos sus atributos
    def __init__(self, nombre, apartamento, salario):
        super().__init__(nombre, apartamento, salario)
