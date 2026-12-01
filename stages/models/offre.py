from django.core.exceptions import ValidationError
from django.db import models


class Offre(models.Model):
    titre = models.CharField(max_length=150)
    description = models.CharField(max_length=150)
    date_debut = models.DateField()
    date_fin = models.DateField()
    nb_places = models.IntegerField()

    competences = models.ManyToManyField(
        "Competence", 
        related_name= "offre"
    )

    entreprise = models.ForeignKey(
        "Entreprise",
        on_delete=models.PROTECT,
        related_name="offres"
    )

    def clean(self):
            if self.date_debut is not None and self.date_fin is not None:  # noqa: SIM102
                if self.date_debut <= self.date_fin:
                    
                    raise ValidationError(
                        {"date_fin": "Le stage doit avoire une date de fin posterieur a la date de debut",
                        "date_debut": "Le stage doit avoire une date de debut anterieure a la date de fin"}
                    )

    class Meta:
        pass