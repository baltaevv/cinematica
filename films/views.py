from django.forms.models import model_to_dict
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Film
from .serializers import FilmListSerializer, FilmDetailSerializer
from rest_framework import status


@api_view(http_method_names=['GET'])
def films_detail_api_view(request, id):
    try:
        films = Film.objects.get(id=id)
    except Film.DoesNotExist:
        return Response(data={'error': 'Film not found!'},
                        status=status.HTTP_404_NOT_FOUND)
    data = FilmDetailSerializer(films, many=False).data
    return Response(data=data)


@api_view(http_method_names=['GET'])
def films_list_api_view(request):
    films = Film.objects.all()

    data = FilmListSerializer(films, many=True).data


    return Response(
        data=data
    )
