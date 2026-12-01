from django.db import models


class Candidature(models.Model):

    statuts = {"Depose": "Depose", "Retenue": "Retenue", "Refuse": "Refuse",}  # noqa: RUF012

    statut = models.CharField(max_length=150, choices=statuts)
    date_depot = models.DateField()


    etudiant = models.ForeignKey(
        "Etudiant", 
        on_delete=models.PROTECT,
        related_name="candidatures"
    )


    offre = models.ForeignKey(
        "Offre",
        on_delete = models.PROTECT,
        related_name="candidatures"
    )


    def __str__(self):
        return [self.statut, self.date_depot]  # noqa: PLE0307


    class Meta:
        constraints = [models.UniqueConstraint(fields=["etudiant", "offre"], name="offre_etudiant")]  # noqa: RUF012

       