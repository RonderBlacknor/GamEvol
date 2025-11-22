from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True, null=False)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('category', kwargs={'category_id': self.pk})

    
class Creator(models.Model):
    first_name = models.CharField(max_length=50, null=False)
    last_name = models.CharField(max_length=50, null=False)
    birth_date = models.DateField(null=True, blank=True)
    biography = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to="creators/%Y/%m/%d", blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_absolute_url(self):
        return reverse('creator', kwargs={'creator_id': self.pk})

class Character(models.Model): 
    name = models.CharField(max_length=100, null=True,)
    last_name = models.CharField(max_length=100, null=True)
    description = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='character_photos/', verbose_name='Фото персонажа', null=True, blank=True)

    def __str__(self):
        return f"{self.name} {self.last_name}"
    
    class Meta: 
        verbose_name = 'Персонаж'
        verbose_name_plural = 'Персонажи'

    
    
    
class Game(models.Model):
    title = models.CharField(max_length=255, unique=True, null=False)
    description = models.TextField(blank=True, null=True)
    poster = models.ImageField(upload_to="poster/", blank=True, null=True)
    release_year = models.IntegerField(
        validators=[MinValueValidator(1900), MaxValueValidator(2100)], 
        null=True, 
        blank=True
    )
    rating = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(10)], 
        default=0.0, 
        blank=True, 
        null=True
    )
    platform = models.TextField(blank=True, null=True)
    memory = models.TextField(blank=True, null=True)
    screen_shot_1 = models.ImageField(upload_to="poster/", blank=True, null=True)
    screen_shot_2 = models.ImageField(upload_to="poster/", blank=True, null=True)
    screen_shot_3 = models.ImageField(upload_to="poster/", blank=True, null=True)

    creator = models.ForeignKey(Creator, on_delete=models.PROTECT, null=True, related_name='creator_game')
    category = models.ManyToManyField(Category, related_name='Game', blank=True)
    character = models.ManyToManyField(Character, related_name='Game', verbose_name='Персонажи')
    time_create = models.DateTimeField(auto_now_add=True)
    time_update = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)
    history_relise = models.TextField(blank=True, null=True)


    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('game', kwargs={'game_id': self.pk})
    
 
 
class Review(models.Model):
    RATING_CHOICES = (
        (1, '1 - Ужасно'),
        (2, '2 - Плохо'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    )

    movie = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='reviews', verbose_name="Фильм")
    
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews', verbose_name="Автор")
    
    text = models.TextField(verbose_name="Текст отзыва")
    rating = models.IntegerField(choices=RATING_CHOICES, verbose_name="Оценка")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Отзыв от {self.author.username} к фильму '{self.movie.title}'"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        unique_together = ('movie', 'author')
