from django.shortcuts import render

def Homepage(request):
    context =  {
        'text': 'Hello from donation page'
    }
    return render(request, 'Eirmon_donation/home.html', context)