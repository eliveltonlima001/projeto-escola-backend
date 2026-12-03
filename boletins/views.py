from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Boletim
from .serializers import BoletimSerializer


class BoletimViewSet(viewsets.ModelViewSet):

    serializer_class = BoletimSerializer

    def get_queryset(self):

        queryset = Boletim.objects.all()

        disciplina = self.request.query_params.get('disciplina')

        situacao = self.request.query_params.get('situacao')

        if disciplina:
            queryset = queryset.filter(
                disciplina__icontains=disciplina
            )

        if situacao:
            queryset = queryset.filter(
                situacao=situacao
            )

        return queryset

    @action(detail=True, methods=['post'])
    def fechar(self, request, pk=None):

        boletim = self.get_object()

        if boletim.situacao != 'cursando':
            return Response(
                {
                    "erro": "Boletim já fechado."
                },
                status=status.HTTP_409_CONFLICT
            )

        media = (
            boletim.nota1 +
            boletim.nota2
        ) / 2

        if media >= 6 and boletim.faltas < 25:
            boletim.situacao = 'aprovado'
        else:
            boletim.situacao = 'reprovado'

        boletim.save()

        return Response(
            {
                "situacao": boletim.situacao
            }
        )


@api_view(['GET'])
def resumo(request):

    total = Boletim.objects.count()

    return Response(
        {
            "total_boletins": total
        }
    )