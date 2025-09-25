import re

class ValidadorUsuario:
    def validar(self, usuario):
        if not usuario.nombre or not usuario.apellido or not usuario.dni:
            raise ValueError("Datos incompletos")

        # Validar correo UNSCH: nombre.apellido.numero@unsch.edu.pe
        patron = r"^[a-z]+\.[a-z]+\.(\d{1,2})@unsch\.edu\.pe$"
        match = re.match(patron, usuario.email)
        if not match:
            raise ValueError("Correo institucional inválido")

        numero_escuela = int(match.group(1))
        if numero_escuela < 1 or numero_escuela > 29:
            raise ValueError("Número de escuela inválido")

        # Validar código: 8 dígitos, empieza con número de escuela
        if len(usuario.codigo) != 8 or not usuario.codigo.isdigit():
            raise ValueError("Código de estudiante inválido")
        if not usuario.codigo.startswith(str(numero_escuela)):
            raise ValueError("Código no corresponde a la escuela del correo")

        print("Usuario validado correctamente")
