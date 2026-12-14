from django.utils import timezone
from django.db import models
from django.db.models.aggregates import Max


class Convention(models.Model):
    stage = models.OneToOneField("Stage", on_delete=models.CASCADE, related_name="convention")


    numero = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    date_signature = models.DateField(null=True, blank=True)


    def save(self, *args, **kwargs):
        if self._state.adding and not self.numero:
            annee = timezone.localdate().year
            prefixe = f"CONV-{annee}-"
            dernier = Convention.objects.filter(numero__startswith=prefixe).aggregate(
                Max("numero"))["numero__max"]
            ordre = int(dernier[-3:]) + 1 if dernier else 1
            self.numero = f"{prefixe}{ordre:03d}"
            
        super().save(*args, **kwargs)