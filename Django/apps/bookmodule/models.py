from django.db import models
from django.utils import timezone

class Publisher(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)


class Author(models.Model):
    name = models.CharField(max_length=200)
    DOB = models.DateField(null=True)


class Book(models.Model):
    title = models.CharField(max_length = 50)
    author = models.CharField(max_length = 50)
    price = models.FloatField(default = 0.0)
    edition = models.SmallIntegerField(default = 1)

    quantity = models.IntegerField(default=1)
    pubdate = models.DateTimeField(default = timezone.now)
    rating = models.SmallIntegerField(default=1)

    publisher = models.ForeignKey(Publisher, null=True, on_delete=models.SET_NULL)
    authors = models.ManyToManyField(Author)


class Address(models.Model):
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.city


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.ForeignKey(
        Address,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name


# ==================================
# LAB 11 - TASK 2
# Many-to-Many Relationship
# ==================================

class Address2(models.Model):
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.city


class Student2(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    addresses = models.ManyToManyField(
        Address2,
        related_name='students'
    )

    def __str__(self):
        return self.name


# ==================================
# LAB 11 - TASK 3
# Image Handling
# ==================================

class PhotoItem(models.Model):
    title = models.CharField(max_length=100)

    description = models.TextField()

    image = models.ImageField(
        upload_to='student_images/'
    )

    def __str__(self):
        return self.title
