"""Práctica 6: gestión de pacientes y citas de un ambulatorio."""

from abc import ABC, abstractmethod


class PeriodoCompletoError(Exception):
    """El periodo no admite más pacientes."""


class SinPacientesError(Exception):
    """El periodo no tiene pacientes citados."""


class Paciente(ABC):
    """Clase base abstracta de los pacientes."""

    def __init__(self, identif: str) -> None:
        self.__identif = identif

    @property
    def identif(self) -> str:
        """Identificador del paciente."""
        return self.__identif

    @abstractmethod
    def tipo(self) -> str:
        """Devuelve el tipo de paciente."""


class Adulto(Paciente):
    """Paciente adulto."""

    def __init__(self, identif: str, en_activo: bool) -> None:
        super().__init__(identif)
        self.__en_activo = en_activo

    def tipo(self) -> str:
        """Devuelve el tipo de paciente."""
        return "Es adulto"

    def esta_activo(self) -> bool:
        """Indica si el paciente está en activo."""
        return self.__en_activo


class Infantil(Paciente):
    """Paciente infantil."""

    def __init__(self, identif: str, edad: int, sexo: str) -> None:
        super().__init__(identif)
        if edad < 0:
            raise ValueError("La edad no puede ser negativa.")
        self.__edad = edad
        self.__sexo = sexo

    def tipo(self) -> str:
        """Devuelve el tipo de paciente."""
        return "Es infantil"

    def es_varon(self) -> bool:
        """Indica si el paciente es de sexo masculino."""
        return self.__sexo == "masculino"


class Citas:
    """Citas de un periodo de 30 minutos."""

    citas_por_periodo: int = 5

    def __init__(self, hora: str) -> None:
        self.__hora = hora
        self.__pacientes_citados: dict[str, Paciente] = {}

    @property
    def hora(self) -> str:
        """Hora del periodo."""
        return self.__hora

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Cita a un paciente si quedan plazas."""
        if len(self.__pacientes_citados) >= Citas.citas_por_periodo:
            raise PeriodoCompletoError("El periodo está completo.")
        self.__pacientes_citados[paciente.identif] = paciente

    def siguiente_paciente(self) -> Paciente:
        """Atiende y elimina al primer paciente citado (FIFO)."""
        if not self.__pacientes_citados:
            raise SinPacientesError("No hay pacientes citados.")
        identif = next(iter(self.__pacientes_citados))
        return self.__pacientes_citados.pop(identif)

    def num_pacientes_citados(self) -> int:
        """Número de pacientes citados en el periodo."""
        return len(self.__pacientes_citados)

    @classmethod
    def asignar_citas_por_periodo(cls, n: int) -> None:
        """Establece el máximo de pacientes por periodo."""
        if n <= 0:
            raise ValueError("El número de citas debe ser mayor que cero.")
        cls.citas_por_periodo = n


class Medico:
    """Médico del ambulatorio."""

    __hora_periodo: list[str] = [
        f"{h:02d}:{m:02d}" for h in range(24) for m in (0, 30)
    ]

    def __init__(self, identif: str, nombre: str, horario: str) -> None:
        self.__identif = identif
        self.__nombre = nombre
        self.__pacientes: dict[str, Paciente] = {}
        self.horario = horario

    @property
    def identif(self) -> str:
        """Identificador del médico."""
        return self.__identif

    @property
    def nombre(self) -> str:
        """Nombre del médico."""
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str) -> None:
        self.__nombre = nombre

    @property
    def horario(self) -> str:
        """Horario de consulta."""
        return self.__horario

    @horario.setter
    def horario(self, horario: str) -> None:
        self.__horario = horario
        inicio, fin = horario.split("-")
        self.__periodos = [
            Citas(hora) for hora in Medico.__hora_periodo if inicio <= hora < fin
        ]

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Asigna un paciente al médico."""
        self.__pacientes[paciente.identif] = paciente

    def obtener_paciente(self, id_paciente: str) -> Paciente | None:
        """Devuelve el paciente con ese identificador o None."""
        return self.__pacientes.get(id_paciente)

    def anadir_cita_paciente(self, hora: str, id_paciente: str) -> bool:
        """Cita a un paciente del médico a la hora indicada."""
        paciente = self.obtener_paciente(id_paciente)
        if paciente is None:
            return False
        for periodo in self.__periodos:
            if periodo.hora == hora:
                try:
                    periodo.anadir_paciente(paciente)
                    return True
                except PeriodoCompletoError:
                    return False
        return False

    def siguiente_cita(self) -> str:
        """Atiende la siguiente cita en orden cronológico."""
        for periodo in self.__periodos:
            if periodo.num_pacientes_citados() > 0:
                paciente = periodo.siguiente_paciente()
                return f"Atendido {paciente.identif} ({periodo.hora})"
        return "No existen más citas pendientes para este médico."

    def periodos_libres(self) -> list[str]:
        """Horas con plazas disponibles."""
        return [
            periodo.hora
            for periodo in self.__periodos
            if periodo.num_pacientes_citados() < Citas.citas_por_periodo
        ]

    def num_periodos(self) -> int:
        """Número de periodos diarios."""
        return len(self.__periodos)

    def num_pacientes(self) -> int:
        """Número de pacientes asignados."""
        return len(self.__pacientes)

    def total_pacientes_citados(self) -> int:
        """Número de pacientes citados hoy."""
        return sum(periodo.num_pacientes_citados() for periodo in self.__periodos)


class Ambulatorio:
    """Centro de atención primaria."""

    def __init__(self, nombre: str) -> None:
        self.__nombre = nombre
        self.__medico: list[Medico] = []

    @property
    def nombre(self) -> str:
        """Nombre del ambulatorio."""
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str) -> None:
        self.__nombre = nombre

    def anadir_medico(self, medico: Medico) -> None:
        """Añade un médico."""
        self.__medico.append(medico)

    def obtener_medico(self, i: int) -> Medico:
        """Devuelve el médico de la posición i."""
        return self.__medico[i]

    def num_medicos(self) -> int:
        """Número de médicos."""
        return len(self.__medico)


def elegir_medico(centro: Ambulatorio) -> Medico:
    """Muestra los médicos y devuelve el elegido."""
    for i in range(centro.num_medicos()):
        print(f"{i}. {centro.obtener_medico(i).nombre}")
    return centro.obtener_medico(int(input("Número de médico: ")))


def main() -> None:
    """Menú interactivo."""
    Citas.asignar_citas_por_periodo(5)
    centro = Ambulatorio("Ambulatorio")
    opcion = ""

    while opcion != "0":
        print("\n1. Alta médico\n2. Alta paciente\n3. Pedir cita")
        print("4. Atender siguiente cita\n5. Consultar estado\n0. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            identif = input("Identificador: ")
            nombre = input("Nombre: ")
            horario = input("Horario (hh:mm-hh:mm): ")
            centro.anadir_medico(Medico(identif, nombre, horario))
        elif opcion == "2":
            medico = elegir_medico(centro)
            identif = input("Identificador: ")
            if input("Tipo (1 adulto, 2 infantil): ") == "1":
                en_activo = input("¿En activo? (s/n): ") == "s"
                medico.anadir_paciente(Adulto(identif, en_activo))
            else:
                edad = int(input("Edad: "))
                sexo = input("Sexo: ")
                medico.anadir_paciente(Infantil(identif, edad, sexo))
        elif opcion == "3":
            medico = elegir_medico(centro)
            identif = input("Identificador del paciente: ")
            print("Horas libres:", ", ".join(medico.periodos_libres()))
            if medico.anadir_cita_paciente(input("Hora: "), identif):
                print("Cita asignada.")
            else:
                print("No se pudo asignar la cita.")
        elif opcion == "4":
            print(elegir_medico(centro).siguiente_cita())
        elif opcion == "5":
            medico = elegir_medico(centro)
            print("Citas pendientes:", medico.total_pacientes_citados())
            print("Pacientes asignados:", medico.num_pacientes())
            print("Horas libres:", ", ".join(medico.periodos_libres()))


def ejecutar_pruebas() -> None:
    """Ejecuta una batería de pruebas verificando las clases y métodos."""
    print("=== INICIANDO PRUEBAS DE LA PRÁCTICA 6 ===")

    # 1. Pruebas de la jerarquía de Pacientes
    adulto_activo = Adulto(identif="11111111A", en_activo=True)
    adulto_inactivo = Adulto(identif="22222222B", en_activo=False)
    infante_nino = Infantil(identif="33333333C", edad=8, sexo="masculino")
    infante_nina = Infantil(identif="44444444D", edad=5, sexo="femenino")

    assert adulto_activo.tipo() == "Es adulto"
    assert adulto_activo.esta_activo() is True
    assert adulto_inactivo.esta_activo() is False
    assert infante_nino.tipo() == "Es infantil"
    assert infante_nino.es_varon() is True
    assert infante_nina.es_varon() is False
    print("✓ Clases Paciente, Adulto e Infantil verificadas correctamente.")

    # 2. Pruebas de Citas y control de excepciones
    Citas.asignar_citas_por_periodo(2)  # Configurar capacidad a 2 para probar el límite
    cita_0900 = Citas("09:00")
    assert cita_0900.hora == "09:00"
    assert cita_0900.num_pacientes_citados() == 0

    cita_0900.anadir_paciente(adulto_activo)
    cita_0900.anadir_paciente(infante_nino)
    assert cita_0900.num_pacientes_citados() == 2

    # Verificar PeriodoCompletoError
    try:
        cita_0900.anadir_paciente(infante_nina)
        assert False, "Debería haber lanzado PeriodoCompletoError"
    except PeriodoCompletoError:
        print("✓ Excepción PeriodoCompletoError capturada y verificada.")

    # Verificar atención FIFO
    atendido1 = cita_0900.siguiente_paciente()
    assert atendido1.identif == "11111111A"
    assert cita_0900.num_pacientes_citados() == 1

    atendido2 = cita_0900.siguiente_paciente()
    assert atendido2.identif == "33333333C"
    assert cita_0900.num_pacientes_citados() == 0

    # Verificar SinPacientesError
    try:
        cita_0900.siguiente_paciente()
        assert False, "Debería haber lanzado SinPacientesError"
    except SinPacientesError:
        print("✓ Excepción SinPacientesError capturada y verificada.")

    # 3. Pruebas de Ambulatorio y Medico
    centro = Ambulatorio("Centro de Salud La Alamedilla")
    assert centro.nombre == "Centro de Salud La Alamedilla"

    dr_perez = Medico("MED001", "Dr. Pérez", "09:00-15:00")
    dr_gomez = Medico("MED002", "Dra. Gómez", "15:00-21:00")

    centro.anadir_medico(dr_perez)
    centro.anadir_medico(dr_gomez)
    assert centro.num_medicos() == 2
    assert centro.obtener_medico(0).identif == "MED001"
    assert centro.obtener_medico(1).nombre == "Dra. Gómez"
    print("✓ Clase Ambulatorio y adición de médicos verificada.")

    # 4. Asignación de pacientes al médico
    dr_perez.anadir_paciente(adulto_activo)
    dr_perez.anadir_paciente(infante_nino)
    assert dr_perez.num_pacientes() == 2
    assert dr_perez.obtener_paciente("11111111A") is not None
    assert dr_perez.obtener_paciente("99999999Z") is None
    print("✓ Asignación y consulta de pacientes del médico verificada.")

    # 5. Citaciones con el médico
    # Paciente no dado de alta -> debe fallar (False)
    assert dr_perez.anadir_cita_paciente("09:00", "44444444D") is False

    # Pacientes dados de alta
    assert dr_perez.anadir_cita_paciente("09:00", "11111111A") is True
    assert dr_perez.anadir_cita_paciente("09:00", "33333333C") is True

    # Periodo completo (límite establecido en 2) -> debe fallar (False)
    paciente_extra = Adulto("55555555E", en_activo=True)
    dr_perez.anadir_paciente(paciente_extra)
    assert dr_perez.anadir_cita_paciente("09:00", "55555555E") is False

    # Citarlo a las 09:30 sí debe funcionar
    assert dr_perez.anadir_cita_paciente("09:30", "55555555E") is True

    assert dr_perez.total_pacientes_citados() == 3
    print("✓ Adición de citas y control de cupo en Medico verificados.")

    # 6. Flujo de atención de citas (cronológico y FIFO)
    msg1 = dr_perez.siguiente_cita()
    assert "11111111A" in msg1
    print(f" -> {msg1}")

    msg2 = dr_perez.siguiente_cita()
    assert "33333333C" in msg2
    print(f" -> {msg2}")

    msg3 = dr_perez.siguiente_cita()
    assert "55555555E" in msg3 and "09:30" in msg3
    print(f" -> {msg3}")

    msg_fin = dr_perez.siguiente_cita()
    assert msg_fin == "No existen más citas pendientes para este médico."
    print(f" -> {msg_fin}")

    assert dr_perez.total_pacientes_citados() == 0
    print("✓ Orden de atención cronológica y vaciado de citas verificado.")

    print("\n=== ¡TODAS LAS PRUEBAS SE SUPERARON EXITOSAMENTE! ===")


if __name__ == "__main__":
    ejecutar_pruebas()
    main()
