from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

movimientos = [
    {"id": 1, "descripcion": "Salario mensual", "monto": 1200.00, "tipo": "ingreso"},
    {"id": 2, "descripcion": "Pago de internet", "monto": 45.50, "tipo": "gasto"},
]
contador_id = 3


def calcular_resumen():
    ingresos = sum(m["monto"] for m in movimientos if m["tipo"] == "ingreso")
    gastos = sum(m["monto"] for m in movimientos if m["tipo"] == "gasto")
    balance = ingresos - gastos
    return round(ingresos, 2), round(gastos, 2), round(balance, 2)


@app.route("/")
def inicio():
    ingresos, gastos, balance = calcular_resumen()
    return render_template(
        "index.html",
        movimientos=movimientos,
        ingresos=ingresos,
        gastos=gastos,
        balance=balance,
    )


@app.route("/registrar", methods=["POST"])
def registrar():
    global contador_id
    descripcion = request.form.get("descripcion", "").strip()
    tipo = request.form.get("tipo", "gasto")
    try:
        monto = float(request.form.get("monto", 0))
    except ValueError:
        monto = 0

    if descripcion and monto > 0 and tipo in ("ingreso", "gasto"):
        movimientos.append({
            "id": contador_id,
            "descripcion": descripcion,
            "monto": round(monto, 2),
            "tipo": tipo,
        })
        contador_id += 1

    return redirect(url_for("inicio"))


@app.route("/eliminar/<int:movimiento_id>")
def eliminar(movimiento_id):
    global movimientos
    movimientos = [m for m in movimientos if m["id"] != movimiento_id]
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)