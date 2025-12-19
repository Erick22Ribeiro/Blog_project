from django.urls import path
from . import views

app_name = 'accounts' # SEMPRE QUE COLOCAR APPNAME PRECISA PASSAR O APPNAME NO HREF

urlpatterns = [
    path('login/', views.login , name='login'),
    path('cadastro/', views.cadastrar , name='cadastro'),
]
