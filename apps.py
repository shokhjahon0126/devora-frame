import inspect

from webob import Request,Response
from parse import parse


class Devora:

    def __init__(self):
        self.router = {}


    def __call__(self,environ, start_response):
        request = Request(environ)
        response = self.handle_request(request)
        return response(environ,start_response)


    def handle_request(self,request):
        response = Response()
        handler, kwargs = self.find_handler(request)

        if handler is not None:

            if inspect.isclass(handler):
                handler = getattr(handler(),request.method.lower(),None)

                if handler is None:
                    response.text = "Method Not Allowed"
                    response.status_code = 405
                    return response
                
            handler(request,response,**kwargs)            
        else:
            self.default_response(response)

        return response

        

    def route(self,path):
        def wrapper(handler):
            assert path not in self.router,"Bu url oldin mavjud iltimos bu url manzilingizni o'zgartiring!"
            self.router[path] = handler
        return wrapper


    def find_handler(self,request):
        for path,handler in self.router.items():
            parsed_result = parse(path,request.path)

            if parsed_result is not None:
                return handler,parsed_result.named

        return None,None

    def default_response(self,response):
        response.status_code = 404
        response.text = "<h1>Page Nout Found</h1>"