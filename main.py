from apps import Devora

app = Devora()


@app.route("/home")
def home(request,response):
    response.text = "Welcom to the Home Page"


@app.route("/admin")
def admin(request,response):
    response.text = "Hi Welcome to the Admin Page"


@app.route("/hello/{name}")
def hello(request,response,name):
    response.text = f"Hello {name}"


@app.route("/books")
class Books:
    def get(self,request,response):
        response.text = "This is get books method"

    def post(self,request,response):
        response.text = "This is post request create books"

"""
"/home":home,
"/admin":admin,
"hello/{name}:hello
"""