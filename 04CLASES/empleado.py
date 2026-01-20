from persona import Persona
class Empleado(Persona):
    def __init__(self, puesto, salario,nombre, edad):
        super().__init__(nombre, edad)
        self.puesto = puesto
        self.salario = salario
    def mostrar_detalles(self):
        return f"""
        Nombre: {self.nombre}
        Edad: {self.edad}
        Puesto: {self.puesto}
        Salario: {self.salario}
        """