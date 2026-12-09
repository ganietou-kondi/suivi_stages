from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from stages.forms import CandidatureForm, StatutCandidatureForm
from stages.models.candidature import Candidature
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre


@login_required
@permission_required("stages.add_candidature", raise_exception=True
                     )
def candidature(request: HttpRequest, offre_id: int) -> HttpResponse:

    offre = get_object_or_404(Offre, pk=offre_id)
    etudiant = get_object_or_404(Etudiant, user=request.user)

    if request.method == "POST":
        Candidatureform = CandidatureForm(request.POST)
        if Candidatureform.is_valid():
            candidature = Candidatureform.save(commit=False)
            candidature.offre = offre
            candidature.etudiant = etudiant

            candidature.save()

            return redirect("stages:detail_offre", offre.pk)
    else:
        Candidatureform = CandidatureForm()

    return render(
        request,
        "stages/candidature.html",
        {"form": Candidatureform, "etudiant": etudiant, "offre": offre},
    )



@login_required
def changer_status_candidature(request: HttpRequest, candidature_id: int) -> HttpResponse:
    user = request.user
    candidature = get_object_or_404(Candidature, pk=candidature_id, offre__entreprise__tuteurs_entreprise__user=user)


    if request.method != "POST":
        return redirect("stages:detail_offre", candidature.offre_id)

    form = StatutCandidatureForm(request.POST, instance=candidature)

    if form.is_valid():
        form.save()

    return redirect("stages:detail_offre", pk=candidature.offre_id)


