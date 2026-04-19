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
    return f'{a} + {b} = {a + b}'

@app.route('/subtract/<int:a>/<int:b>')
def subtract(a, b):
    return f'{a} - {b} = {a - b}'   

@app.route('/multiply/<int:a>/<int:b>')
def multiply(a, b): 
    return f'{a} * {b} = {a * b}'       


if __name__ == '__main__':    
    app.run(debug=True)   