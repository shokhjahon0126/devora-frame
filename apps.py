from webob import Request,Response



class Devore:

    def __init__(self):
        self.router = {}

    def __call__(self,environ, start_response):
        request = Request(environ)
        response = self.handle_request(request)
        return response(environ,start_response)
    

    def handle_request(self,request):
        response = Response()
        handler = self.find_handler(request,response)

        if handler is not None:
            handler(request,response)
        else:
            self.default_response(response)

        return response

    

    def find_handler(self,request,response):
        for path,handler in self.router.items():
            if request.path == path:
                return handler  


    def route(self,path):
        def wrapper(handler):
            self.router[path] = handler
            return handler
        
        return wrapper


    def default_response(self,response):
        response.text = '<h1>Page Not Fount</h1>'
        response.status_code = 404

        return response
