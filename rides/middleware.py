# create and test custom middleware 
class CustomMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # BEFORE view logic
        print("Before view")

        response = self.get_response(request)

        # AFTER view logic
        print("After view")

        return response

