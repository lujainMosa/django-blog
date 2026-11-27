from rest_framework import serializers
from ..models import Post


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        #fields=('title_id', 'title', 'content', 'author', 'created_at', 'updated_at')
        read_only_fields = ('title_id',)#just to make sure that the id field is read-only and cannot be modified when creating or updating a Post instance.
        extra_kwargs = {
            'author': {
                'required': True,
                'allow_null': False
                },
                 'categories': {
                 'required': True,
                'allow_empty': False
                   }
                }