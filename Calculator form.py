from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/form", methods=["GET", "POST"])
def form():
    result = None  

    if request.method == "POST":
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            op = request.form['op']  

            # Performing calculations 
            if op == "+":
                result = num1 + num2
            elif op == "-":
                result = num1 - num2
            elif op == "x":
                result = num1 * num2
            elif op == "÷":
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = "Error (Divide by Zero)"
        except (KeyError, ValueError):
            result = "Error: Invalid Input"

    return render_template("form calc.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
