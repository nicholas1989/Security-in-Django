from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.sessions.models import Session

# Create your views here.
def home(request):
    request.session['test'] = '12345'
    request.session['payment_id'] = '98765'
    request.session.set_test_cookie()
    
    context = {
        'payment_id': request.session['payment_id']
    }
    
    if request.method == 'POST':
        session = Session.objects.get(pk=request.session.session_key) if request.session.session_key else None
        print(session.session_key)
        print(session.session_data)
        print(session.expire_date)
        print(session.get_decoded())
        test = request.session['test']
        print(test)
        #if request.session.test_cookie_worked():
        #    request.session.delete_test_cookie()
        #    return HttpResponse("You're logged in.")
        #else:
        #    return HttpResponse("Please enable cookies and try again.")
        
       
    return render(request, 'home.html', context)


def session_required_view(request, payment_id):
    if payment_id == request.session.get('payment_id', None):
        return HttpResponse(f"Your payment id is here: {payment_id}")
    return HttpResponse("No payment id is not here.")
    #if request.session.get('payment_id', None) is not None:
    #    return HttpResponse("Your payment id is here.")
    #return HttpResponse("No payment id is not here.")