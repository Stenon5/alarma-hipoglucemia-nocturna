import pytest

from alarma_nocturna import parametros


@pytest.fixture(scope="session")
def p():
    return parametros.cargar()
