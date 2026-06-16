from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect

def index(request):
    return render(request, 'index.html')

def cadastro(request):
    if request.method == 'POST':
        dados = {
            'nome': request.POST.get('nome'),
            'cpf': request.POST.get('cpf'),
            'nascimento': request.POST.get('nascimento'),
            'ocupacao': request.POST.getlist('ocupacao')
        }
        request.session['dados_cadastro'] = dados
        return redirect('sucesso')
    return render(request, 'cadastro.html')

def sucesso(request):
    dados = request.session.get('dados_cadastro', {})
    return render(request, 'sucesso.html', {'dados': dados})

def login_usuario(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        if email == 'admin@email.com' and senha == '123':
            return redirect('perfil')
        else:
            return redirect('login')
    return render(request, 'login.html')

def perfil(request):
    return render(request, 'perfil.html')
