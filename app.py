from flask import Flask, render_template

app = Flask(__name__)

@app.route("/notas")
def notas():
    boletim = [
        {"estudantes": "Ana", "nota1": 8.5, "nota2": 9.0},
        {"estudantes": "Bruno", "nota1": 5.0, "nota2": 6.0},
        {"estudantes": "Carlos", "nota1": 3.5, "nota2": 4.0},
        {"estudantes": "Juliana", "nota1": 6.0, "nota2": 3.5},
        {"estudantes": "Diana", "nota1": 7.0, "nota2": 7.5},
    ]
 
    return render_template("notas.html", boletim=boletim)

if __name__ == "__main__":
    app.run(debug=True)
