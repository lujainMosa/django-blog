from rest_framework import serializers
from ..models import Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        #fields=('id', 'username', 'email', 'first_name', 'last_name')
        read_only_fields = ('id',)#just to make sure that the id field is read-only and cannot be modified when creating or updating a User instance.