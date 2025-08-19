from django.db import models

class Artigo(models.Model):
    descricao = models.TextField()

    def __str__(self):
        return self.descricao[:50]


class Publicacao(models.Model):
    titulo = models.CharField(max_length=200)
    artigos = models.ManyToManyField(Artigo, related_name="publicacoes")

    def __str__(self):
        return self.titulo
