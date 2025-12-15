"""
Serializers for users app.
"""
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Municipalidad, Favorito, HistorialLectura


class MunicipalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Municipalidad
        fields = ['id', 'nombre', 'departamento', 'codigo']


class UserSerializer(serializers.ModelSerializer):
    municipalidad = MunicipalidadSerializer(read_only=True)
    municipalidad_id = serializers.PrimaryKeyRelatedField(
        queryset=Municipalidad.objects.all(),
        source='municipalidad',
        write_only=True,
        required=False
    )
    nombre_completo = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'nombre_completo', 'role', 'municipalidad', 'municipalidad_id',
            'cargo', 'telefono', 'foto', 'onboarding_completado',
            'date_joined', 'ultimo_acceso'
        ]
        read_only_fields = ['id', 'date_joined', 'ultimo_acceso']

    def get_nombre_completo(self, obj):
        return obj.get_full_name() or obj.username


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    municipalidad_id = serializers.PrimaryKeyRelatedField(
        queryset=Municipalidad.objects.all(),
        source='municipalidad',
        required=False
    )

    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password_confirm',
            'first_name', 'last_name', 'municipalidad_id', 'cargo'
        ]

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({
                'password_confirm': 'Las contraseñas no coinciden.'
            })
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError('Credenciales incorrectas.')


class FavoritoSerializer(serializers.ModelSerializer):
    articulo_titulo = serializers.CharField(source='articulo.titulo', read_only=True)
    articulo_dependencia = serializers.CharField(
        source='articulo.dependencia.nombre', 
        read_only=True
    )

    class Meta:
        model = Favorito
        fields = ['id', 'articulo', 'articulo_titulo', 'articulo_dependencia', 'created_at']
        read_only_fields = ['id', 'created_at']


class HistorialLecturaSerializer(serializers.ModelSerializer):
    articulo_titulo = serializers.CharField(source='articulo.titulo', read_only=True)
    articulo_dependencia = serializers.CharField(
        source='articulo.dependencia.nombre', 
        read_only=True
    )

    class Meta:
        model = HistorialLectura
        fields = [
            'id', 'articulo', 'articulo_titulo', 'articulo_dependencia',
            'progreso', 'ultima_lectura'
        ]
        read_only_fields = ['id', 'ultima_lectura']
