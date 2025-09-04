from django.shortcuts import render
from datetime import datetime

# Create your views here.

def inicio(request):
    datos = {
        'usuario': 'Lukas',
        'fecha': datetime.now() 
    }
    return render(request, 'blog/inicio.html', datos)

#def inicio2(request):
#    lista = ['Teclado', 'Mouse', 'Monitor']
#    return render(request, 'blog/inicio.html', {'productos': lista})
