from abc import ABC, abstractmethod

class TipoUsuario(ABC):
    @abstractmethod
    def costo(self): pass

class EstudiantePregrado(TipoUsuario):
    def costo(self): return 15

class EstudiantePosgrado(TipoUsuario):
    def costo(self): return 15

class Docente(TipoUsuario):
    def costo(self): return 5

class Administrativo(TipoUsuario):
    def costo(self): return 10

