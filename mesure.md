### La mesure
## 4.1
a- 13 requetes. On a 6 offres en base de donnee. N+1
b- print(connection.queries[-1])
{'sql': 'SELECT "stages_competence"."id", "stages_competence"."libelle" FROM "stages_competence" INNER JOIN "stages_offre_competences" ON ("stages_competence"."id" = "stages_offre_competences"."competence_id") WHERE "stages_offre_competences"."offre_id" = 6', 'time': '0.000'}
Contien la derniere requete sql enregistre par django.

L'ORM Django ne récupère pas nécessairement toutes les informations associées à un objet dans une seule requête. Certains accès aux relations déclenchent des requêtes supplémentaires.

c- Avec 200 offres on aurait 401 requete avec 2000 on aurait 4001 requete
 
## 4.2
sans les 2 : 13 requetes
avec select_related : 7 requetes
avec prefetch_related : 2 requetes

### Django propose deux outils : select_related() et prefetch_related().

Parce que les deux relations sont de types différents.

* select_related() est utilisé pour les relations simples, notamment ForeignKey et OneToOneField.
* prefetch_related() est utilisé pour les relations multiples, notamment ManyToManyField et les relations inverses de type un-à-plusieurs.


La distainction entre les 2 est la maniere dont ils recuperent les donnees au niveaux de la base de donnee
select_related() fait une jointure
prefetch_related() fait une requete supplementaire

### 5.1

a- NoReverseMatch at /detail_offre/1/
Au chargement de la page.
noreversematch car elle signale immédiatement que le nom de route utilisé dans le template est incorrect.
b-On aurait un 404

### Restitution 

2.
select_related est utiliser pour recuperer un objet lie a une relation simple (one tone field ou foreing key)
prefetch_related est utiliser pour recuperer un objet lie a une relation multiple.

3.
*La flexibilité :* si l'adresse de la page change dans urls.py, il faut modifier manuellement les templates contenant cette adresse.
*La fiabilité :* Django ne vérifie pas automatiquement que l'adresse écrite en dur correspond à une route existante lors du rendu du template. Une erreur peut donc apparaître seulement lorsque l'utilisateur clique sur le lien.
Avec {% url %}, Django génère l'adresse à partir du nom de la route et peut signaler immédiatement un nom incorrect lors du rendu du template.

