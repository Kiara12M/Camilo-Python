from empleados import Persona,empleado
p1 = Persona(nombre="Kiara", departamento="12", salario=20000)
print(p1.nombre,p1.departamento,p1.salario)

p1.nombre = "Saray" #para cambiar el nombre si quisieramos
print(p1.nombre)
p1.cobroBien()
p1.saludar()
print(p1)


print(p1.vacacciones)
print("-------------------------")
e1=empleado(nombre="Ale",departamento="13",salario=15000)
print(e1)
