import datetime

import pytest
from django.contrib.auth.models import Group, Permission, User

from stages.models.candidature import Candidature
from stages.models.competence import Competence
from stages.models.enseignant_referent import EnseignantReferent
from stages.models.entreprise import Entreprise
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre
from stages.models.stage import Stage
from stages.models.tuteur_entreprise import TuteurEntreprise


@pytest.fixture
def groupe_etudiant(db):
    groupe = Group.objects.create(name="etudiants")
    groupe.permissions.set(
        [Permission.objects.get(codename="add_candidature")]
    )
    return groupe


@pytest.fixture
def entreprise(db):
    entreprise = Entreprise.objects.create(
        nom="Kara1",
        ville="Kara",
        secteur="service informatique",
        contact="contacta@gmail.com",
        email="contacte@gmail.com",
    )

    entreprise.save()
    return entreprise


@pytest.fixture
def offre(entreprise) -> Offre:
    offre = Offre.objects.create(
        titre="Developpeur web Django1", 
        description="Developpement d'une application web avec Django.", 
        date_debut="2026-06-01", 
        date_fin="2026-08-31", 
        nb_places=2, 
        entreprise=entreprise
        )

    offre.competences.add(Competence.objects.create(libelle="Django1"))  
    offre.save()
    return offre 




@pytest.fixture
def etudiants(db, groupe_etudiant):
    etudiants = []
    for numero, (prenom, nom, sexe) in enumerate(
        [("Afi", "mensah", "F")]
    ):
        etudiants.append(
            Etudiant.objects.create(
                user=User.objects.create_user(username=f" IF--{numero:03}"),
                nom=nom,
                prenom=prenom,
                sexe=sexe,
                date_naissance=datetime.date(2004,1,1),
                email=f"IF-{numero:03}",
                promotion=2027,
            )
        )

    groupe_etudiant.user_set.set(etudiant.user for etudiant in etudiants)
    
    return etudiants    



@pytest.fixture
def tuteur(entreprise):
    tuteur= TuteurEntreprise(
        user = User.objects.create_user(username="super tuteur"),
        entreprise=entreprise,
        nom="Tuteur",
        prenom="Abdoul",
        sexe='M',
        date_naissance=datetime.date(1984,1,1),
        email='abdul@gmail.com'
    )

    tuteur.save()
    return tuteur





@pytest.fixture
def tuteur_concurrent(db):
    entreprise_concurrente= Entreprise.objects.create(
        nom="Kara2",
        ville="Kara",
        secteur="service informatique",
        contact="contcte@gmail.com",
    )
    user = User.objects.create_user(username="tuteur concurrent", email="tuteurconcurent@gmail.com", password="123tuteur")

    tuteur_concurrent = TuteurEntreprise(
        user=user,
        entreprise=entreprise_concurrente,
        nom="Tuteur",
        prenom="Abdoul",
        sexe='M',
        date_naissance=datetime.date(1984,1,1),
        email='abdul@gmail.com'
    )

    tuteur_concurrent.save()
    return tuteur_concurrent


@pytest.fixture
def candidature0(db, offre, etudiants):
    candidature = Candidature(
        etudiant=etudiants[0], 
        offre=offre, 
        date_depot="2026-04-01", 
        statut="Retenue"
    )
    candidature.save()
    return candidature


@pytest.fixture
def offre1(entreprise):
    return Offre.objects.create(
        titre="Developpeur web Django2",
        description="Deuxieme offre",
        date_debut="2026-06-01",
        date_fin="2026-08-31",
        nb_places=1,
        entreprise=entreprise,
    )


@pytest.fixture
def candidature1(db, offre1, etudiants):
    candidature = Candidature(
        etudiant=etudiants[0], 
        offre=offre1, 
        date_depot="2026-04-01", 
        statut="Retenue"
    )
    candidature.save()
    return candidature




@pytest.fixture
def enseignant0(db):
    enseignant = EnseignantReferent(
        user = User.objects.create_user(username="super enseignant"),
        nom="Pierre", 
        prenom="Jean", 
        sexe="H", 
        date_naissance=datetime.date(1980, 3, 15), 
        email="pierre.amouzou@example.com")

    enseignant.save()
    return enseignant 


@pytest.fixture
def enseignant1(db):
    enseignant = EnseignantReferent(
        user = User.objects.create_user(username="super enseignant1"),
        nom="Pierre1", 
        prenom="Jean1", 
        sexe="H", 
        date_naissance=datetime.date(1980, 3, 15), 
        email="pierre.amouzou@example.com")

    enseignant.save()
    return enseignant 




@pytest.fixture
def stage0(db, candidature0, tuteur, enseignant0):
    stage0 = Stage(
        sujet="Developpement d'une application Django", 
        candidature=candidature0, 
        tuteur_entreprise=tuteur, 
        enseignant_referent=enseignant0
    )

    stage0.save()
    return stage0




@pytest.fixture
def stage1(db, candidature1, tuteur, enseignant1):
    stage1 = Stage(
        sujet="Developpement d'une application Django", 
        candidature=candidature1, 
        tuteur_entreprise=tuteur, 
        enseignant_referent=enseignant1
    )

    stage1.save()
    return stage1


@pytest.fixture
def offres(db, entreprise):
    return [
        Offre.objects.create(
            titre=f"Offre {n}",
            description="Offre de test",
            date_debut="2026-06-01",
            date_fin="2026-08-31",
            nb_places=1,
            entreprise=entreprise,
        )
        for n in range(1, 6)
    ]


@pytest.fixture
def stages(db, offres, tuteur, enseignant0, etudiants):
    stages = []
    for n, offre in enumerate(offres, start=1):
        candidature = Candidature.objects.create(
            etudiant=etudiants[0],
            offre=offre,
            date_depot="2026-04-01",
            statut="Retenue",
        )
        stages.append(
            Stage.objects.create(
                sujet=f"Stage {n}",
                candidature=candidature,
                tuteur_entreprise=tuteur,
                enseignant_referent=enseignant0,
            )
        )
    return stages


