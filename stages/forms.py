from django import forms

from .models import Candidature, Offre


class OffreForm(forms.ModelForm):
    
    class Meta :
        model = Offre
        fields = (  
            "titre",
            "description",
            "date_debut",
            "date_fin",
            "nb_places",
            "competences",
        )


class CandidatureForm(forms.ModelForm):
    class Meta:
        model = Candidature 
        fields = (
            "date_depot",
        )
        widgetes = {"date_debut": forms.SelectDateWidget()}  # noqa: RUF012


class StatutCandidatureForm(forms.ModelForm):
    class Meta:
        model= Candidature
        fields= ("statut",)
    
    

































