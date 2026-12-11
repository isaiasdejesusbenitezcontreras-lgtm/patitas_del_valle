import pytest

from app_agenda.views import validar_cita
from conftest import proxima_fecha


def como_texto(fecha):
    return fecha.strftime("%Y-%m-%dT%H:%M")


def test_cita_valida_no_tiene_errores(servicio, mascota):
    fecha_hora, errores = validar_cita(servicio, mascota, como_texto(proxima_fecha(1)))
    assert errores == []
    assert fecha_hora is not None


@pytest.mark.parametrize(
    "dia, hora, minuto, texto_del_error",
    [
        (6, 10, 0, "domingos"),
        (2, 7, 0, "8:00 a.m. a 5:00 p.m."),
        (2, 17, 0, "8:00 a.m. a 5:00 p.m."),
        (2, 10, 15, "en punto o y media"),
    ],
    ids=["domingo", "antes de abrir", "a la hora de cierre", "minutos 15"],
)
def test_reglas_de_horario(servicio, mascota, dia, hora, minuto, texto_del_error):
    _, errores = validar_cita(servicio, mascota, como_texto(proxima_fecha(dia, hora, minuto)))
    assert any(texto_del_error in error for error in errores)


def test_formato_de_fecha_invalido(servicio, mascota):
    fecha_hora, errores = validar_cita(servicio, mascota, "mañana a las tres")
    assert fecha_hora is None
    assert "Indique una fecha y hora válidas." in errores


def test_sin_mascota_es_error(servicio):
    _, errores = validar_cita(servicio, None, como_texto(proxima_fecha(1)))
    assert "Seleccione una de sus mascotas." in errores