from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def welcome():
    return render_template('form.html')

@app.route('/', methods=['POST'])
def result():
    temp = request.form.get("temp", type=float, default=0)
    unit_1 = request.form.get("unit_1")
    unit_2 = request.form.get("unit_2")

    if unit_1 == 'Celsius':
        if unit_2 == 'Celsius':
            result = temp
        elif unit_2 == 'Fahrenheit':
            result = temp * 1.8 + 32
        elif unit_2 == 'Kelvin':
            result = temp + 273.15
        else:
            result = "Invalid"

    elif unit_1 == 'Fahrenheit':
        if unit_2 == 'Celsius':
            result = (temp - 32) / 1.8
        elif unit_2 == 'Fahrenheit':
            result = temp
        elif unit_2 == 'Kelvin':
            result = temp + 459.67
        else:
            result = "Invalid"

    elif unit_1 == 'Kelvin':
        if unit_2 == 'Celsius':
            result = temp - 273.15
        elif unit_2 == 'Fahrenheit':
            result =(temp * 1.8) - 459.67
        elif unit_2 == 'Kelvin':
            result = temp
        else:
            result = "Invalid"
    else:
        result = "Invalid input"

    return render_template('form.html', entry=result)

if __name__ == '__main__':
    app.run(debug=True)
