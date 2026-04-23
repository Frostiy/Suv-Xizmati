from django.contrib.auth.models import AbstractUser
from django.db import models

class Suv(models.Model):
    brend = models.CharField(max_length=100)
    narx = models.FloatField()
    litr = models.FloatField()
    batafsil = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.brend

class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    manzil = models.TextField()
    qarz = models.FloatField(blank=True, null=True)

    def __str__(self):
        return self.ism

class Admin(AbstractUser):
    yosh = models.IntegerField()
    ish_vaqti = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Haydovchi(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.ism

class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.CASCADE)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True)
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.SET_NULL, null=True)

    miqdor = models.IntegerField()
    umumiy_narx = models.FloatField()

    def save(self, *args, **kwargs):
        self.umumiy_narx = self.miqdor * self.suv.narx
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.mijoz} -> {self.suv} -> {self.miqdor}"

