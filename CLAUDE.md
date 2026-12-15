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
- Cours et activités élèves : arborescence `classe/<classe>/...` (`classe/3PM/`, `classe/3PM/revision/`, `classe/3PM/M7_geometrie/<activite>/`, `classe/CAP/1ere|Terminale/`, `classe/bacpro/2ndBP|1ereBP|TaleBP/`). Chaque dossier a un `index.html` qui liste son contenu, avec un fil d.Ariane. Pas d.accents ni d.espaces dans les noms de dossiers. Chaque activité doit être utilisable sur téléphone (iPhone et Android). Ne pas publier les écrans de projection prof (ils contiennent les codes de déverrouillage).
- Après tout ajout ou déplacement de ressource : lancer `python3 outils/qr_liste.py` pour mettre à jour la page `qr/` (QR codes à projeter, générés dans le navigateur).
- Jamais de données d'élèves (noms, notes, groupes) : le dépôt est public.
- Licence des contenus : CC BY-NC-SA 4.0.

## Rythme
- Une tâche programmée passe en revue les tickets chaque mois, le 15 au matin ; Etienne valide les pull requests le même jour.

## Crédits
- Le jeu s'appelle « Tuyo le Plombier · Défi des opérations » : ne pas utiliser le nom Mathador dans le titre ni dans le jeu. Il reprend le principe et le barème de base de Mathador (Éric Trouillot, Réseau Canopé, marque déposée). Garder la mention de crédit et de non-affiliation sur l'accueil, le catalogue et le jeu.
