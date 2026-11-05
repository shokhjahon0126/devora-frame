from apps import Devore


app = Devore()

@app.route('/home')
def home(request,response):
    response.text = "<h1> Welcome to home Page</h1>"


@app.route('/about')
def home(request,response):
    response.text = "<h1> Welcome to About Page</h1>"

@app.route('/contact')
def contact(request,response):
    response.text = "<h1> Welcome to Contact Page</h1>"


@app.route('hello/{name}')
def hello(request,response,name):
    response.text = f'Hi {name}'

    