from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, usuario): pass

class EmailNotificador(Notificador):
    def enviar(self, usuario):
        print(f"Email enviado a {usuario.email}")
