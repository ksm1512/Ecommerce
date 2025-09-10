from django.shortcuts import render
from .models import *

# Create your views here.
def home(req):
    return render(req,'home.html')


def login(req):
    if req.method == 'POST':
        loginemail = req.POST['email']
        loginpassword = req.POST['password']
        try:
            record = logintable.objects.get(email=loginemail)
            if record.password == loginpassword:
                return render(req, 'home.html')
            else:
                err = "Password does not match!"
                return render(req, 'login.html', {'FT': err})
        except logintable.DoesNotExist:
            err = "Email does not match!"
            return render(req, 'login.html', {'FT': err})
    else:
        return render(req, 'login.html')

