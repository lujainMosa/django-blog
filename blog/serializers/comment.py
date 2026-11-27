from rest_framework import serializers
from ..models import Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        #fields=('id', 'username', 'email', 'first_name', 'last_name')
        read_only_fields = ('id',)#just to make sure that the id field is read-only and cannot be modified when creating or updating a User instance.
        extra_kwargs = {
                    'author': {
                        'required': True,
                        'allow_null': False
                        },
                         'post': {
                         'required': True,
                        'allow_null': False
                           }
                        }