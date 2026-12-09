from datetime import date

from django.contrib.auth.models import User
from django.urls import reverse

from stages.models import competence
from stages.models.candidature import Candidature
from stages.models.entreprise import Entreprise
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre
from stages.models.tuteur_entreprise import TuteurEntreprise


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
        reverse("stages:candidature_offre", args=[offre1.id]), data={"date_depot":"2026-02-02"}
    )



    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")
    assert not Candidature.objects.exists()




def test_un_etudiant_candidate_en_son_propre_nom(client, db, etudiants):
    entreprise1 = Entreprise.objects.create(nom="ecobank1", ville="Sokode1")
  
    offre1 = Offre.objects.create(titre="Developpeur web Django1", description="Developpement d'une application web avec Django.", date_debut="2026-06-01", date_fin="2026-08-31", nb_places=2, entreprise=entreprise1)
    # etudiant1 = Etudiant.objects.create(user=user1, nom="Kossi1", prenom="Ama1", sexe="Femme", date_naissance="2003-02-10", email="kossi@example.com1", matricule="ETU0011", promotion="2026")
    etudiant1 = etudiants[0]

    client.force_login(etudiant1.user)
    response = client.post(
        reverse("stages:candidature_offre", args=[offre1.id]), data={"date_depot":"2026-02-02"}
    )

    assert Candidature.objects.get().etudiant == etudiant1





def test_un_tuteur_ne_peut_pas_candidater(client, db):
    entreprise1 = Entreprise.objects.create(nom="ecobank1", ville="Sokode1")
    user1 = User.objects.create_user(
        username="koffi1",
        email="koffi@example.com1",
        password="password123",
    )
    tuteur1 = TuteurEntreprise.objects.create(user=user1, nom="Koffi", prenom="Jean", sexe="Homme", date_naissance="1985-05-12", email="jean.koffi@example.com", entreprise=entreprise1)
    offre1 = Offre.objects.create(titre="Developpeur web Django1", description="Developpement d'une application web avec Django.", date_debut="2026-06-01", date_fin="2026-08-31", nb_places=2, entreprise=entreprise1)


    client.force_login(tuteur1.user)
    response = client.post(
        reverse("stages:candidature_offre", args=[offre1.id]), data={"date_depot":"2026-02-02"}
    )

    assert response.status_code == 403




def test_un_tuteur_peut_approuver_une_candidature(client, tuteur, etudiants, offre):
    entreprise1 = Entreprise.objects.create(nom="ecobank1", ville="Sokode1")
    etudiant1 = etudiants[0]

    candidature = Candidature.objects.create(
        etudiant = etudiant1,
        offre=offre,
        date_depot="2026-05-01"
    )

    client.force_login(tuteur.user)
    response = client.post(
        reverse("stages:changer_statut", args=[candidature.pk]),
        {"statut": "Retenue"}
    )

    assert response.status_code==302





def test_un_tuteur_concurrent_peut_approuver_une_candidature(client, tuteur_concurrent, etudiants, offre):
    entreprise1 = Entreprise.objects.create(nom="ecobank1", ville="Sokode1")
    etudiant1 = etudiants[0]
    candidature = Candidature.objects.create(
        etudiant = etudiant1,
        offre=offre,
        date_depot="2026-05-01"
    )

    client.force_login(tuteur_concurrent.user)
    response = client.post(
        reverse("stages:changer_statut", args=[candidature.pk]),
        {"statut": "Retenue"}
    )

    assert response.status_code==404



def test_changer_statut_candidature(client, etudiants, offre):
    etudiant1 = etudiants[0]

    candidature = Candidature.objects.create(
        etudiant = etudiant1,
        offre=offre,
        date_depot="2026-05-01"
    )

    response = client.post(reverse("stages:changer_statut", args=[candidature.pk]),
        {"statut": "Retenue"}
    )

    assert response.status_code==302
    assert response.headers["Location"].startswith("/accounts/login")


def test_un_etudiant_connecter_resoit_une_404(client, etudiants, offre):
    etudiant1 = etudiants[0]
    candidature = Candidature.objects.create(
        etudiant = etudiant1,
        offre=offre,
        date_depot="2026-05-01"
    )

    client.force_login(etudiant1.user)
    response = client.post(reverse("stages:changer_statut", args=[candidature.pk]),
        {"statut": "Retenue"}
    )

    assert response.status_code==404



def test_anonyme_ne_peut_pas_publier(client, entreprise):

    response = client.post(reverse("stages:publier_offre", args=[entreprise.pk]))
    
    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")
    assert not Offre.objects.exists()




def test_etudiant_ne_peut_pas_publier(client, etudiants, entreprise, db):
    client.force_login(etudiants[0].user)
    response = client.post(reverse("stages:publier_offre", args=[entreprise.pk]))

    assert response.status_code == 404
    assert not Offre.objects.exists()






def test_tuteur_concurrent_ne_peut_pas_publier(client, tuteur_concurrent, entreprise, db):
    client.force_login(tuteur_concurrent.user)
    response = client.post(reverse("stages:publier_offre", args=[entreprise.pk]))

    assert response.status_code == 404
    assert not Offre.objects.exists()


def test_tuteur_peut_publier_pour_son_entreprise(client, tuteur, entreprise):
    client.force_login(tuteur.user)
    competence1 = competence.Competence.objects.create(libelle="html")

    response = client.post(reverse("stages:publier_offre", args=[entreprise.pk]), data={"titre": "Developpeur web Django",
            "description": "Developpement d'une application web avec Django.",
            "date_debut": "2026-06-01",
            "date_fin": "2026-08-31",
            "nb_places": 2,
            "competences": [competence1.pk],})

    assert response.status_code == 302
    offre = Offre.objects.get()
    assert offre.entreprise == entreprise