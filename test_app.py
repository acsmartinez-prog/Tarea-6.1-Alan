import pytest
import app as finance_app


@pytest.fixture
def client():
    finance_app.app.config["TESTING"] = True
    finance_app.movimientos = [
        {"id": 1, "descripcion": "Venta", "monto": 500.00, "tipo": "ingreso"},
        {"id": 2, "descripcion": "Almuerzo", "monto": 50.00, "tipo": "gasto"},
    ]
    finance_app.contador_id = 3

    with finance_app.app.test_client() as client:
        yield client


def test_calculo_resumen(client):
    ingresos, gastos, balance = finance_app.calcular_resumen()
    assert ingresos == 500.00
    assert gastos == 50.00
    assert balance == 450.00


def test_pagina_inicio(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "450.00" in respuesta.get_data(as_text=True)


def test_registrar_movimiento_valido(client):
    client.post(
        "/registrar",
        data={"descripcion": "Bono", "monto": "100", "tipo": "ingreso"},
        follow_redirects=True,
    )
    assert len(finance_app.movimientos) == 3
    _, _, balance = finance_app.calcular_resumen()
    assert balance == 550.00


def test_rechazar_monto_invalido(client):
    client.post(
        "/registrar",
        data={"descripcion": "Error", "monto": "-20", "tipo": "gasto"},
        follow_redirects=True,
    )
    assert len(finance_app.movimientos) == 2


def test_eliminar_movimiento(client):
    client.get("/eliminar/2", follow_redirects=True)
    assert len(finance_app.movimientos) == 1
    _, _, balance = finance_app.calcular_resumen()
    assert balance == 500.00