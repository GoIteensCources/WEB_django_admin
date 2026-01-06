from django.contrib import admin
from .models import Author, Article


class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "views", "published", "created_at"]
    list_filter = ["title", "author", "created_at"]
    search_fields = ["title", "content", "author__name"]

admin.site.register(Author)
admin.site.register(Article, ArticleAdmin)
