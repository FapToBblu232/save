from django.db import models
from django.contrib.auth.models import User

# from gramm.managers import DefaultManager, PostManager
from django.db.models import Index

# Create your models here.

class UserProfile(models.Model):
    avatar = models.CharField(verbose_name="Аватарка пользователя", max_length=255)
    nickname = models.CharField(verbose_name="Никнейм пользователя", max_length=255)
    user = models.ForeignKey(User, verbose_name="Пользователь", on_delete=models.CASCADE)

class DefaultContentModel(models.Model):
    created_at = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name="Дата последнего обновления", auto_now=True)

    likes_count = models.IntegerField(verbose_name="Количество лайков")
    dislikes_count = models.IntegerField(verbose_name="Количество дизлайков")

    class Meta:
        abstract = True

class Question(DefaultContentModel):
    title = models.CharField(verbose_name="Заголовок", max_length=400)
    content = models.TextField(verbose_name="Контент вопроса", max_length=4000)
    autor = models.ForeignKey(User, verbose_name="Автор", on_delete=models.SET_NULL, null=True)

class Answer(DefaultContentModel):
    question = models.ForeignKey("questions.Question", verbose_name="Родительский вопрос", on_delete=models.CASCADE)
    content = models.TextField(verbose_name="Контент ответа", max_length=4000)
    author = models.ForeignKey(User, verbose_name="Автор", on_delete=models.SET_NULL, null=True)
    parent_answer = models.ForeignKey("questions.Answer", verbose_name="Корневой ответ", null=True, blank=True, default=None, on_delete=models.CASCADE)

class ReactiomDefaultModel(models.Model):
    author = models.ForeignKey(User, verbose_name="Кто поставил", on_delete=models.CASCADE)
    is_like = models.BooleanField(verbose_name="Лайк ли это?")

    class Meta:
        abstract = True

class AnswerReaction(ReactiomDefaultModel):
    answer = models.ForeignKey("questions.Answer", verbose_name="Родительский ответ", on_delete=models.CASCADE)

class QuestionReaction(ReactiomDefaultModel):
    question = models.ForeignKey("questions.Question", verbose_name="Родительский вопрос", on_delete=models.CASCADE)