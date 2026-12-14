# la première convention de 2027 est CONV-2027-001, la suivante CONV-2027-002 ;
# la première convention de 2028 est CONV-2028-001, même s’il en existe en 2027 ;
# enregistrer de nouveau une convention existante ne change pas son numéro ;

import datetime

from django.db import IntegrityError, transaction
from freezegun import freeze_time
import pytest

from stages.models.convention import Convention


@freeze_time("2027-01-15")
def test_la_premiere_convention_2027_est_CONV_2027_001_la_suivante_CONV_2027_002(db, stage0, stage1):

    c1 = Convention.objects.create(stage=stage0)
    c2 = Convention.objects.create(stage=stage1)

    assert c1.numero == "CONV-2027-001"
    assert c2.numero == "CONV-2027-002"



def test_la_premiere_convention_2028_est_CONV_2028_001_meme_s_il_existe_en_2027(db, stage0, stage1):
    with freeze_time("2027-06-01"):
        convention_2027 = Convention.objects.create(stage=stage0)

    with freeze_time("2028-01-10"):
        convention_2028 = Convention.objects.create(stage=stage1)

    assert convention_2027.numero == "CONV-2027-001"
    assert convention_2028.numero == "CONV-2028-001"






@freeze_time("2027-01-15")
def test_enregistrer_de_nouveau_une_convention_existante_ne_change_pas_son_numéro(db, stage0, stage1):
    
    c1 = Convention.objects.create(stage=stage0)
        
    assert c1.numero == "CONV-2027-001"

    # on la signe plus tard, puis on la ré-enregistre
    c1.date_signature = datetime.date(2027, 2, 1)
    c1.save()

    c1.refresh_from_db()
    assert c1.numero == "CONV-2027-001"

    # le ré-enregistrement n'a pas "consommé" de numéro
    suivante = Convention.objects.create(stage=stage1)
    assert suivante.numero == "CONV-2027-002"


@freeze_time("2027-03-01")
def test_s_il_existe_cinq_conventions_en_2027_et_qu_on_supprime_la_troisième_la_suivante_porte_le_numéro_CONV_2027_006(db, stages):
    conventions = [Convention.objects.create(stage=stage) for stage in stages]

    assert [c.numero for c in conventions] == [
        "CONV-2027-001",
        "CONV-2027-002",
        "CONV-2027-003",
        "CONV-2027-004",
        "CONV-2027-005",
    ]

    conventions[2].delete()

    # le stage de la convention supprimée est de nouveau libre
    suivante = Convention.objects.create(stage=stages[2])
    assert suivante.numero == "CONV-2027-006"


@freeze_time("2027-01-15")
def test_deux_conventions_ne_peuvent_pas_avoir_le_meme_numero(db, stage0, stage1):
    premiere = Convention.objects.create(stage=stage0)
    assert premiere.numero == "CONV-2027-001"

    # on force un numéro déjà pris, comme le ferait un code bogué
    with pytest.raises(IntegrityError), transaction.atomic():
        Convention.objects.create(stage=stage1, numero=premiere.numero)

    assert Convention.objects.count() == 1    