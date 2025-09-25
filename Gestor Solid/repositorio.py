from abc import ABC, abstractmethod

class Repositorio(ABC):
    @abstractmethod
    def guardar(self, usuario): pass

class MySQLRepositorio(Repositorio):
    def guardar(self, usuario):
        print(f"Guardando {usuario.nombre} {usuario.apellido} en MySQL")
