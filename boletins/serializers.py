from rest_framework import serializers
from .models import Boletim


class BoletimSerializer(serializers.ModelSerializer):

    class Meta:
        model = Boletim

        fields = [
            'id',
            'aluno_nome',
            'disciplina',
            'nota1',
            'nota2',
            'faltas',
            'situacao',
            'data_criacao'
        ]

        read_only_fields = [
            'id',
            'situacao',
            'data_criacao'
        ]

    def validate_nota1(self, value):
        if value < 0 or value > 10:
            raise serializers.ValidationError(
                "A nota deve estar entre 0 e 10."
            )
        return value

    def validate_nota2(self, value):
        if value < 0 or value > 10:
            raise serializers.ValidationError(
                "A nota deve estar entre 0 e 10."
            )
        return value

    def validate_faltas(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Faltas não podem ser negativas."
            )
        return value