from django.shortcuts import redirect
from django.urls import path, include
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('configuracoes/', views.configurações, name='configurações'),
    path('configuracoes/meusDados/', views.meusDados, name='meusDados'), #assim
    #ou assim :
    #path('meusDados/', views.meusDados, name='meusDados')
    #e no html chamar <a href="{% url 'meusDados'%}">
    path('configuracoes/meusDados/editarDados/', views.editarDados, name='editarDados'),
   
    path('excluirConta/', views.excluirConta, name='excluirConta'),
    path('posts/', views.posts, name='posts')
   

]