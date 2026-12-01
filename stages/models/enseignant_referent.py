from django.conf import settings
from django.db import models

from .personne import Personne


class EnseignantReferent(Personne):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=False
    )


    class Meta(Personne.Meta):
        pass