import re

fecha = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")
medico = re.compile(r"Dra?\. .*")


def anonimizar(informe: str) -> str:
    """Elimina los datos sensibles de un informe médico."""
    lineas = informe.split("\n")

    for linea in lineas:
        if medico.search(linea):
            dia_c, mes_c, anio_c = fecha.search(linea).groups()
            dia_c = int(dia_c)
            mes_c = int(mes_c)
            anio_c = int(anio_c)

    resultado = ""
    for linea in lineas:
        if linea.startswith("Nombre:"):
            linea = "Nombre: PACIENTE"
        elif linea.startswith("Fecha de nacimiento:"):
            dia, mes, anio = fecha.search(linea).groups()
            dia = int(dia)
            mes = int(mes)
            anio = int(anio)
            edad = anio_c - anio
            if (mes_c, dia_c) < (mes, dia):
                edad -= 1
            linea = f"Edad: {edad}"
        else:
            linea = fecha.sub("FECHA", linea)
            linea = medico.sub("MEDICO", linea)
        resultado += linea + "\n"

    return resultado


def main() -> None:
    informe = ('Informe clínico de Urgencias\n'
               'Nombre: Juan Pérez López\n'
               'Género: Hombre\n'
               'Fecha de nacimiento: 12/05/1980\n'
               'Motivo de consulta: dolor abdominal\n'
               '12/05/2023 Dr. Ramírez\n'
               'Tratamiento: reposo y analgésicos')
    print(anonimizar(informe))


if __name__ == "__main__":
    main()