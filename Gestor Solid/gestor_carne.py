class GestorCarne:
    def __init__(self, validador, generador, notificador, repositorio, impresora):
        self.validador = validador
        self.generador = generador
        self.notificador = notificador
        self.repositorio = repositorio
        self.impresora = impresora

    def procesar(self, usuario):
        self.validador.validar(usuario)
        costo = usuario.tipo_usuario.costo()
        print(f"Costo del carné: S/ {costo}")
        self.generador.generar(usuario)
        self.repositorio.guardar(usuario)
        self.impresora.imprimir(usuario)
        self.notificador.enviar(usuario)
