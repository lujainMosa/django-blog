from django.contrib import admin

from blog.models.category import Category
from blog.models.comment import Comment
from blog.models.post import Post
from blog.models.user import User


# Register your models here.
@admin.register(Post)

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'title_id', 'author','created_date', 'updated_date')
    search_fields = ('title', 'title_id','author__username')  # Assuming author is a ForeignKey to User model
    list_filter = ('title', 'title_id', 'author')
    ordering = ('title', 'title_id', 'author')  # Order by title and then by title_id

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'first_name' )

admin.site.register(Category)  # Register the Category model with default admin options
admin.site.register(Comment)  # Register the Comment model with default admin options
