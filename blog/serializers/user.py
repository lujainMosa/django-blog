
from rest_framework import serializers
from ..models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        #fields=('id', 'username', 'email', 'first_name', 'last_name')
        read_only_fields = ('id',)#just to make sure that the id field is read-only and cannot be modified when creating or updating a User instance.