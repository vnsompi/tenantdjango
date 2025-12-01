
from rest_framework.response import Response
from rest_framework import status



def health(request):
    return Response({"status": "ok", "schema": request.tenant.schema_name},status =status.HTTP_200_OK )
