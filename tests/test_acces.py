from django.contrib.auth.models import User
from django.urls import reverse

from stages.models.candidature import Candidature
from stages.models.entreprise import Entreprise
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre


def test_un_anonyme_est_renvoye_a_la_connexion(client, db):
    entreprise1 = Entreprise.objects.create(nom="ecobank1", ville="Sokode1")
    user1 = User.objects.create_user(
        username="kossi1",
        email="kossi@example.com1",
        password="password123",
    )
    offre1 = Offre.objects.create(titre="Developpeur web Django1", description="Developpement d'une application web avec Django.", date_debut="2026-06-01", date_fin="2026-08-31", nb_places=2, entreprise=entreprise1)
    etudiant1 = Etudiant.objects.create(user=user1, nom="Kossi1", prenom="Ama1", sexe="Femme", date_naissance="2003-02-10", email="kossi@example.com1", matricule="ETU0011", promotion="2026")

    # etudiant = etudiants[0]
    response = client.post(
        reverse("stages:candidature_offre", args=[offre1.id, etudiant1.id])
    )

  
  

    assert response.status_code == 302
    assert response.headers["Location"] == "/accounts/login"
    assert not Candidature.objects.exists()

