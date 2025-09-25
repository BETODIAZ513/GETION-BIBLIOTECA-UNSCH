from usuario import Usuario
from tipos_usuario import EstudiantePregrado
from validador import ValidadorUsuario
from generador import GeneradorCarne
from notificador import EmailNotificador
from repositorio import MySQLRepositorio
from impresora import ImpresoraCarne
from gestor_carne import GestorCarne

if __name__ == "__main__":
    # Escuela de Sistemas -> número 27
    usuario = Usuario(
        nombre="Luis",
        apellido="Figuroa Mendez",
        dni="12345678",
        email="luis.figueroa.27@unsch.edu.pe",
        codigo="27012345",
        tipo_usuario=EstudiantePregrado()
    )

    gestor = GestorCarne(
        ValidadorUsuario(),
        GeneradorCarne(),
        EmailNotificador(),
        MySQLRepositorio(),
        ImpresoraCarne()
    )
    gestor.procesar(usuario)
