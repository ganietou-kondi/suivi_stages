from django.urls import path

from . import views

app_name = "stages"
urlpatterns = [

   

    path("entreprises/", views.liste_entreprises, name="liste_entreprises"),

    path("offres/publier/<int:entreprise_id>", views.publier_offre, name="publier_offre"),

    path("offre/<int:offre_id>/<int:etudiant_id>/candidater", views.candidature, name="candidature_offre"),

    path("candidature/<int:candidature_id>/", views.changer_status_candidature, name="changer_statut" ),
    
    path("", views.liste_offres, name="liste_offres"),

    path("detail_offre/<int:pk>/", views.detail_offre, name="detail_offre"),

    path("entreprise/<int:pk>/", views.detail_entreprise, name="detail_entreprise"),

    
]



