from stages.models import Entreprise


def test_une_entreprise_s_affiches_avec_sa_ville(db):
    entreprise = Entreprise.objects.create(  
        nom="Sokode Numerique",
        ville="Sokode",
        secteur="service informatique",
        contact = "sokode@gmail.com"
    )
    assert str(entreprise) == "Sokode Numerique (Sokode)"  


def test_list_entreprise(db):
    pass


# def liste_entreprises(request):
#     return render(
#         request,
#         "stages/liste_entreprises.html",
#         {"entreprises": Entreprise.objects.all()},
#     )
