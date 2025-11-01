#from django.contrib.auth.middleware import AuthenticationMiddleware
#from django.utils.deprecation import MiddlewareMixin


from django.shortcuts import redirect


class PaymentSessionMiddleware(object):
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Logic to initialize or manage payment sessions can be added here
        response = self.get_response(request)
        return response
    
    def process_request(self, request):
        return None

    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.user.feedback_required:
            return redirect('feedback_form')
        return None