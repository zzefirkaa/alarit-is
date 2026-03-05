from django.shortcuts import render

#Головна сторінка, де інформація про компанію, контакти і т.д.
def home(request):
    return render(request, 'home.html')


def login_page(request):
    return render(request, 'login.html')



