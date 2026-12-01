from django.conf import settings
from django.db import models

from .personne import Personne


class TuteurEntreprise(Personne):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=False
    )
    entreprise = models.ForeignKey(
        "entreprise",
        on_delete=models.PROTECT,
        related_name="tuteurs_entreprise"
    )


    class Meta(Personne.Meta):
        verbose_name = "tuteur"