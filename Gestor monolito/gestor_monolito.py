# gestor_carne_incorrecto.py

class GestorCarne:
    def __init__(self, usuario):
        self.usuario = usuario

    def validar_usuario(self):
        # Valida nombre y DNI
        if not self.usuario.get("dni") or not self.usuario.get("nombre") or not self.usuario.get("apellido"):
            raise ValueError("Datos incompletos del usuario")

        # Valida correo institucional (acoplado aquí)
        correo = self.usuario.get("email")
        if not correo.endswith("@unsch.edu.pe"):
            raise ValueError("Correo no es institucional")

        # Valida número de escuela en correo
        try:
            numero = int(correo.split("@")[0].split(".")[-1])
            if numero < 1 or numero > 29:
                raise ValueError("Número de escuela no válido en correo")
        except:
            raise ValueError("Formato de correo inválido")

        # Valida código de estudiante (8 dígitos, empieza con num. escuela)
        codigo = self.usuario.get("codigo")
        if len(codigo) != 8 or not codigo.isdigit() or not codigo.startswith(str(numero)):
            raise ValueError("Código de estudiante inválido")

        print("Usuario validado correctamente")

    def calcular_costo(self):
        if self.usuario["tipo"] == "estudiante_pregrado":
            return 15
        elif self.usuario["tipo"] == "estudiante_posgrado":
            return 15
        elif self.usuario["tipo"] == "docente":
            return 5
        elif self.usuario["tipo"] == "administrativo":
            return 10

        else:
            return 0

    def generar_carne(self):
        print(f"Generando carné para {self.usuario['nombre']} {self.usuario['apellido']}")

    def enviar_notificacion(self):
        print(f"Enviando email a {self.usuario['email']}")

    def guardar_en_bd(self):
        print("Guardando datos en MySQL directamente")

    def imprimir_carne(self):
        print("Imprimiendo carné en impresora de biblioteca")


# Ejemplo
if __name__ == "__main__":
    usuario = {
        "nombre": "Luis",
        "apellido": "Figueroa Mendez",
        "dni": "12345678",
        "email": "luis.figueroa.27@unsch.edu.pe",
        "codigo": "27012345",
        "tipo": "estudiante_pregrado"
    }
    gestor = GestorCarne(usuario)
    gestor.validar_usuario()
    print("Costo:", gestor.calcular_costo())
    gestor.generar_carne()
    gestor.guardar_en_bd()
    gestor.imprimir_carne()
    gestor.enviar_notificacion()
