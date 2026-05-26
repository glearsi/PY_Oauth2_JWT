"""
URL configuration for appsegoauth2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.decorators.csrf import csrf_exempt

from graphene_django.views import GraphQLView

from  .schema import schema 
from  .view_jwt  import ObtainJwtFromOAuthView 

urlpatterns = [
    path('admin_app1/', admin.site.urls),
    path('accounts/' , include ('allauth.urls') ),
    path('o/' , include ('oauth2_provider.urls',namespace='oauth2_provider') ),
    path('api/v1/auth/exchange-oauth-for-jwt/' , ObtainJwtFromOAuthView.as_view(), name='exchange_oauth_for_jwt' ),
    path( 'graphql/' , csrf_exempt( GraphQLView.as_view( graphiql=False , schema=schema ) ) ),
]
