# division
from flask import Flask
example =  Flask(__name__)

@example.route('/')
def hello_world():  
    return 'Hello, World! from madhuri'

@example.route('/divide/<int:a>/<int:b>')
def divide(a,b):
    # business logic
    if b == 0:
        return 'Division by zero is not allowed'
    return f'{a}/{b} = {a/b}'


#Postgres Connection



if __name__ == '__main__':
    example.run(debug=True)
