from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from stages.forms import OffreForm
from stages.models.competence import Competence
from stages.models.entreprise import Entreprise

# Create your views here.
from ..models.offre import Offre


def liste_offres(request):
    offres = Offre.objects.select_related('entreprise').prefetch_related('competences')
    return render(
        request,
        "stages/liste_offres.html",
        {"offres": offres},
    )



def detail_offre(request, pk):
    offre = get_object_or_404(Offre.objects.select_related("entreprise").prefetch_related("competences", "candidatures", "candidatures__etudiant"), pk=pk)
   

    return render(
        request, 
        "stages/detail_offre.html", 
        {"offre": offre}
    )


@login_required
def publier_offre(request: HttpRequest, entreprise_id: int) -> HttpResponse:
    user = request.user
    entreprise = get_object_or_404(
        Entreprise, pk=entreprise_id, tuteurs_entreprise__user=user
    )

    if request.method == "POST":
        form = OffreForm(request.POST)
        if form.is_valid():
            offre = form.save(commit=False)
            offre.entreprise = entreprise
            offre.save()
            form.save_m2m()
            return redirect("stages:detail_offre", offre.pk)
    else:
        form = OffreForm()

    return render(
        request,
        "stages/publier_offre.html",
        {
            "entreprise": entreprise, "form": form
        }
    )

