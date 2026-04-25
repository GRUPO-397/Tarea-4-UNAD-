"""
Clase abstracta Servicio + herencia + polimorfismo.
Incluye sobrecarga en cálculo de costos.
"""

from abc import ABC, abstractmethod


class Servicio(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_costo(self, impuesto=0, descuento=0):
        pass


class ReservaSala(Servicio):
    def __init__(self, horas):
        super().__init__("Sala")
        if horas <= 0:
            raise ValueError("Horas inválidas")
        self.horas = horas

    def calcular_costo(self, impuesto=0, descuento=0):
        costo = self.horas * 50000
        costo += costo * impuesto
        costo -= costo * descuento
        return costo


class AlquilerEquipo(Servicio):
    def __init__(self, dias):
        super().__init__("Equipo")
        if dias <= 0:
            raise ValueError("Días inválidos")
        self.dias = dias

    def calcular_costo(self, impuesto=0, descuento=0):
        costo = self.dias * 30000
        costo += costo * impuesto
        costo -= costo * descuento
        return costo


class Asesoria(Servicio):
    def __init__(self, horas):
        super().__init__("Asesoria")
        if horas <= 0:
            raise ValueError("Horas inválidas")
        self.horas = horas

    def calcular_costo(self, impuesto=0, descuento=0):
        costo = self.horas * 80000
        costo += costo * impuesto
        costo -= costo * descuento
        return costo