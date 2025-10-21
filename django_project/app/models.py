from django.db import models

class Inscription(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(default='')
    niveau_etude = models.CharField(
        max_length=20,
        choices=[
            ('LICENCE1', 'Licence 1'),
            ('LICENCE2', 'Licence 2'),
            ('LICENCE3', 'Licence 3'),
            ('MASTER1', 'Master 1'),
            ('MASTER2', 'Master 2'),
        ]
    )
    concours = models.CharField(
        max_length=10,
        choices=[
            ('TWIN', 'TWIN'),
            ('SRIT', 'SRIT'),
            ('ENTD', 'ENTD'),
            ('DASI', 'DASI'),
            ('MP2I', 'MP2I'),
            ('RTEL', 'RTEL'),
            ('SIGL', 'SIGL'),
            ('CSIA', 'CSIA'),
        ]
    )
    etablissement_precedent = models.CharField(max_length=200)
    date_inscription = models.DateTimeField(auto_now_add=True)
    code_unique = models.CharField(max_length=20, unique=True, blank=True)  # Pour le code-barre

    def save(self, *args, **kwargs):
        if not self.code_unique:
            import uuid
            self.code_unique = str(uuid.uuid4())[:8].upper()  # Génère un code unique court
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.concours}"