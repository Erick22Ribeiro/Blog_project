from django.shortcuts import render, redirect
""" from accounts.models import Usuario """   #forma pouco segura de fazer, é melhor usar o sistema de cadastro do próprio django
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login

# Create your views here.
def login(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        senha = request.POST.get('senha')

        user = authenticate(request, username=email, password=senha)    #autentica o usuário

        if user is not None:    #login bem sucedido
            auth_login(request, user)
            return redirect('/home/')
        
        else:   #login falhou
            erro = "Email ou senha incorretos"
            return render(request, 'accounts/login.html', {'erro':erro})

    return render(request, 'accounts/login.html')

#-------------------------------------------------------------

def cadastrar(request):

    if request.method == 'POST':

        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        user = User.objects.create_user(    # Cria usuário com senha criptografada
            username = email,
            email = email,
            password = senha,   # create_user já criptografa automaticamente
            first_name = nome
        )

        """ Usuario.objects.create(
            nome = nome,
            email = email,              #primeira forma que eu fiz(sem usar o próprio sistema de login do django)
            senha = senha,
        ) """

        auth_login(request, user)

        return redirect('/home/')

    return render(request, 'accounts/cadastro.html')


