from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    result = None
    if request.method == "POST":
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
        operation = request.form.get("operation")

        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

    return render_template("calculator.html", result=result)

@app.route("/converter", methods=["GET", "POST"])
def converter():
    output = None
    if request.method == "POST":
        value = float(request.form.get("value"))
        conversion = request.form.get("conversion")

        if conversion == "km_to_m":
            output = value * 1000
        elif conversion == "m_to_km":
            output = value / 1000
        elif conversion == "c_to_f":
            output = (value * 9/5) + 32
        elif conversion == "f_to_c":
            output = (value - 32) * 5/9

    return render_template("converter.html", output=output)

if __name__ == "__main__":
    app.run(debug=True)
