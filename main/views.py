from django.shortcuts import render
from .models import Produto

def index(request):
    produtos = Produto.objects.all()
    dados = {
        'nome_do_time': 'Cruzeiro Eterno',
        'nome_do_jogador': 'Rodrigo Geraldo Teixeira',
        'idade': '47 anos',
        'produtos': produtos
    }

    return render(request, 'index.html', dados)

def contato(request):
    return render(request, 'contato.html')

