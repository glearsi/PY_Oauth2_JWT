import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.utils.timezone import now

from oauth2_provider.models import AccessToken
from graphql_jwt.refresh_token.shortcuts import create_refresh_token
from graphql_jwt.shortcuts import get_token

@method_decorator(csrf_exempt, name='dispatch')
class ObtainJwtFromOAuthView(View):

    def post(self,request,*args, **kwargs):
        try:
            #extraigo Authorization de cabecera
            auth_header = request.headers.get('Authorization')
            if not auth_header or not auth_header.startswith("Bearer "):
                return HttpResponseBadRequest( json.dumps({"error":"Missing Oauth2 token"}), content_type="application/json" )
            
            #extraigo token
            oauth_token = auth_header.replace("Bearer ","").strip()
            #valido token oauth2
            try:
                access_token = AccessToken.objects.get(token=oauth_token)
                #if not access_token.is_valid():
                #   return JsonResponse({"error":"Oauth2 no valido"}, status=400)
                if access_token.expires < now():
                    return JsonResponse({"error":"Oauth2 token expired"}, status=400)
                
                user = access_token.user
                if not user or not user.is_active:
                    return JsonResponse({"error":"User invalid or inactive"}, status=400)
            except AccessToken.DoesNotExist:
                return JsonResponse({"error":"Invalid Oauth2 token"}, status=401)
            
            #genero JWT
            jwt_token = get_token(user)
            refresh_token_obj = create_refresh_token(user)
            refresh_token = str(refresh_token_obj)

            return  JsonResponse({"token": jwt_token , "refreshToken":refresh_token })
        except Exception as e:
            return JsonResponse({"error": str(e) }, status=500)



