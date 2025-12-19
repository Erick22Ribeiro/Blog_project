from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from core.models import Post

# Create your views here.

@login_required
def home(request):

    if request.method =='POST':

        titulo = request.POST.get('titulo')
        conteudo = request.POST.get('conteudo')
        
        Post.objects.create(
            titulo = titulo,
            conteudo = conteudo,
            autor = request.user,
        )

        return redirect('/home/')
    
    posts = Post.objects.all().order_by('-created_at') #mostra todos os objetos em ordem de postagem
    
    return render(request, 'blog/home.html', {'posts': posts})

#-------------------------------------------------------------

@login_required                 #faz com que seja necessário o login para acessar
def configurações(request):

    #logout
    if request.method == 'POST':    #se clicou no no botão, entra no if

        logout(request)
        return redirect('/login/')

    return render(request, 'core/configuracoes.html', {'user': request.user})

#-------------------------------------------------------------

def meusDados(request):

    return render(request, 'core/meusDados.html')

#-------------------------------------------------------------

def editarDados(request):

    if request.method == 'POST':

        nome = request.POST.get('nome')
        email = request.POST.get('email')

        user = request.user
        user.first_name = nome
        user.email = email
        user.username = email
        user.save()

        return redirect('/home/configuracoes/meusDados/')

    return render(request, 'core/editarDados.html')

#-------------------------------------------------------------

def excluirConta(request):

    if request.method == 'POST':

        user = request.user

        logout(request)

        user.delete()

        return redirect('/cadastro/')

    return render(request, 'core/excluirConta.html')

#-------------------------------------------------------------

def posts(request):

    if request.method == 'POST':

        post_id = request.POST.get('post_id')

        try:
            post = Post.objects.get(id = post_id, autor = request.user)
            post.delete()
        except Post.DoesNotExist:  
            pass

        return redirect('/home/posts/')


    posts = Post.objects.filter(autor = request.user).order_by('-created_at') #mostra os posts apenas do usuário logado e em ordem de postagem


    return render(request, 'core/posts.html', {'posts': posts})

