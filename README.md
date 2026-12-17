# FOOTMATCH ⚽

Application web de recherche et de réservation de terrains de football.

## Fonctionnalités

- Inscription et connexion des joueurs.
- Recherche des terrains par ville.
- Consultation des détails et tarifs.
- Réservation d'un créneau.
- Consultation et annulation des réservations du joueur.
- Gestion des terrains et des réservations depuis l'administration Django.
- Les comptes gestionnaires sont créés par l'administrateur.

## Accès au projet

- **Dépôt GitHub :** https://github.com/anasoukha2007-code/FOOTMATCH
- **Code source :** https://github.com/anasoukha2007-code/FOOTMATCH/tree/main
- **Application web :** Déploiement en préparation.
- **Administration :** Accessible après déploiement de l'application.

## Installation (Windows / VS Code)

Ouvrir le terminal dans le dossier du projet :

```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Pour accéder à l'application en local, lancer le serveur puis ouvrir :

http://127.0.0.1:8000/

Administration locale :

http://127.0.0.1:8000/admin/

## Première configuration

1. Connectez-vous à `/admin/` avec le superutilisateur.
2. Créez des terrains dans **Terrains**.
3. Ajoutez des créneaux dans **Créneaux** (date, heure de début et heure de fin).
4. Pour créer un gestionnaire, créez un utilisateur dans **Users**, puis cochez `is_staff` si cette personne doit accéder à l'administration. Pour un rôle gestionnaire limité, attribuez-lui le groupe `Gestionnaires` et utilisez les permissions Django appropriées.
5. Les joueurs peuvent s'inscrire depuis le site.

## Important

- La version initiale ne traite pas les paiements en ligne.
- Une réservation est enregistrée avec le statut « En attente ». Le gestionnaire ou l'administrateur peut la confirmer depuis l'administration.
- Pour un vrai déploiement, configurez `DEBUG=False`, `ALLOWED_HOSTS`, une base PostgreSQL et des variables d'environnement pour `SECRET_KEY`.

## Équipe du projet

- Anas Oukha
- Ayoub Moussaoui

## Collaboration

Le projet FOOTMATCH est développé en collaboration.

Les membres utilisent Git et GitHub pour partager le code, suivre les modifications et organiser le travail.
