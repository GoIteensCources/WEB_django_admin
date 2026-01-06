from django.db import models

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")
    
    def __str__(self) -> str:
        return f"Q: {self.question_text}"
    
    class Meta:
        ordering = ["-pub_date"]

        verbose_name = "Запитання"
        verbose_name_plural = "Запитання"

class Choice(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)
    
    def __str__(self) -> str:
        return f"C: {self.choice_text}"
    
    class Meta:

        verbose_name = "Відповідь"
        verbose_name_plural = "Відповіді"
