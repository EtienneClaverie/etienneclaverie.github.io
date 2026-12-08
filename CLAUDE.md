# Consignes pour Claude sur ce dépôt

Site GitHub Pages d'Etienne Claverie : ressources de maths pour le lycée professionnel (Bac Pro, CAP, 3PM) et page de présentation (prof de maths + facilitation).

## Traiter les tickets
- Lire le ticket, reformuler la demande en une phrase dans le commentaire de la pull request.
- Une pull request par ticket, avec une branche nommée `ticket-<numéro>`. Ne jamais pousser directement sur `main` sans l'accord d'Etienne.
- Si la demande est ambiguë ou change la pédagogie de l'activité (barème, niveau, notion travaillée), poser la question dans le ticket plutôt que trancher.
- Tester mentalement les cas limites (nombres générés, division, affichage mobile) et le dire dans la PR.

## Conventions
- Langue : français, vouvoiement pour les profs, tutoiement dans les ressources élèves.
- Chaque ressource = un seul fichier HTML autonome (aucune dépendance externe, aucun CDN), qui doit marcher hors ligne depuis une clé USB.
- Tout fichier HTML commence exactement par `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">`.
- Une ressource vit dans `maths/<nom-court>/index.html` et a une ligne dans `maths/index.html` et une carte sur la page d'accueil.
- Jamais de données d'élèves (noms, notes, groupes) : le dépôt est public.
- Licence des contenus : CC BY-NC-SA 4.0.

## Tester les jeux
- Procédure standard (détaillée dans le README) : prise en main individuelle → parties en classe entière, chaque élève jouant à tour de rôle devant la classe, pour repérer les améliorations → retour au jeu individuel.
- Quand un ticket vient d'une partie en classe entière, le traiter comme un retour d'observation : regrouper les améliorations par jeu dans une même PR si c'est possible.

## Rythme
- Une tâche programmée passe en revue les tickets chaque mois, le 15 au matin ; Etienne valide les pull requests le même jour.

## Crédits
- Le jeu s'appelle « Tuyo le Plombier · Défi des opérations » : ne pas utiliser le nom Mathador dans le titre ni dans le jeu. Il reprend le principe et le barème de base de Mathador (Éric Trouillot, Réseau Canopé, marque déposée). Garder la mention de crédit et de non-affiliation sur l'accueil, le catalogue et le jeu.
