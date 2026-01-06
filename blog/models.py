from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=30)

    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Автори"

    def __str__(self):
        return self.name


class Article(models.Model):

    title = models.CharField()      # 255
    content = models.TextField()
    views = models.IntegerField(default=0)
    author = models.ForeignKey(Author, 
                               on_delete=models.CASCADE, 
                               related_name='articles',
                               null=True, blank=True)
    published = models.BooleanField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}: Views:{self.views}"


    class Meta:
        ordering = ['-created_at']

        verbose_name = "Стаття"
        verbose_name_plural = "Статті"
