def formatar_timestamp(segundos):

    horas = int(segundos // 3600)

    minutos = int(
        (segundos % 3600) // 60
    )

    segundos = int(
        segundos % 60
    )

    return (
        f"{horas:02}:"
        f"{minutos:02}:"
        f"{segundos:02}"
    )