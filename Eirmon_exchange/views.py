from django.shortcuts import render

def Exchange_Homepage(request):
    context = {
        'homepage':'Hello from home page'
    }
    return render(request, 'Eirmon_exchange/home.html', context)
