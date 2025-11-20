from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    hashed_password = serializers.CharField(write_only=True, required=True, min_length=4)

    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'hashed_password', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        hashed_password = validated_data.pop('hashed_password')
        user = User(**validated_data)
        user.set_password(hashed_password)
        user.save()
        return user

    def update(self, instance, validated_data):
        hashed_password = validated_data.pop('hashed_password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if hashed_password:
            instance.set_password(hashed_password)
        instance.save()
        return instance
