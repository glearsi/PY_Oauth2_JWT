import graphene
import graphql_jwt

from graphene_django.types import DjangoObjectType
from graphql_jwt.decorators import login_required
#from graphql_jwt.refresh_token.mutations import RefreshToken as RefreshTokenMutation 

from django.contrib.auth.models import User
from db_general.models.general.mod_productos import ProductoVenta


class UserType(DjangoObjectType):
    class Meta:
        model = User
        fields = ("id", "username", "email")

class ProductosType(DjangoObjectType):
    class Meta:
        model = ProductoVenta
        fields = ( "id","name" )

class Query(graphene.ObjectType):
    me = graphene.Field(UserType)
    productos = graphene.List( ProductosType )

    @login_required
    def resolve_me(self, info):
        return info.context.user
    
    @login_required
    def resolve_productos(self,info):
        return  ProductoVenta.objects.all()

# MUTACIONES 
# 
# JWT
class AuthMutations( graphene.ObjectType ):
    #obtienen JWT con el user y pass
    token_auth    = graphql_jwt.ObtainJSONWebToken.Field()
    #renovar jwt con refresh token
    verify_token  = graphql_jwt.Verify.Field()
    #verificar validez del token
    refresh_token = graphql_jwt.Refresh.Field()
#
#
class Mutation(AuthMutations,  graphene.ObjectType):
    pass

schema = graphene.Schema(query=Query, mutation=Mutation)