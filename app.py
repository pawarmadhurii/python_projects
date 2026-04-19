from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():  
    return 'Hello, World! from madhuri'

@app.route('/welcome')
def welcome():  
    return 'Welcome to Flask! from madhuri'

@app.route('/greet/<name>')
def greet(name):            
    return f'Hello, {name}! Welcome to Flask! from madhuri'

@app.route('/add/<int:a>/<int:b>')  
def add(a, b):
    c = a + b
    return f'{a} + {b} = {c}'

@app.route('/subtract/<int:a>/<int:b>')
def subtract(a, b):
    c = a - b
    return f'{a} - {b} = {c}'

@app.route('/multiply/<int:a>/<int:b>')
def multiply(a, b): 
    c = a * b
    return f'{a} * {b} = {c}'       


if __name__ == '__main__':    
    app.run(debug=True)   