# Journal des améliorations

Toutes les modifications des ressources, de la plus récente à la plus ancienne. Le détail technique de chaque modification est dans l'[historique des commits](https://github.com/EtienneClaverie/etienneclaverie.github.io/commits/main).

## 16 décembre 2026 · Brevetobêtes, le jeu phare

- **Brevetobêtes · Les automatismes du brevet** rejoint le site ([`maths/brevetobetes/`](maths/brevetobetes/)) et devient le jeu mis en avant sur la page d'accueil. 12 créatures, une par automatisme de la partie 1 du DNB Pro, sans calculatrice.
- Il reçoit les améliorations téléphone de Fractobêtes : déplacement au doigt, sauvegarde automatique, « Précédent » pendant un combat = fuir, bouton 🗑 Nouvelle partie.
- **Le défi de la grande échelle** (3PM) : l'onglet JEUX propose maintenant Brevetobêtes à la place de Fractobêtes.
- Fractobêtes reste au catalogue des jeux. QR code : [`qr/brevetobetes.png`](qr/brevetobetes.png).

## 16 décembre 2026 · QR codes à projeter

- Nouvelle page [`qr/`](qr/) : toutes les ressources (classes, activités, révisions, jeux, quiz live) avec leur QR code, une recherche, et un clic pour l'afficher en grand à projeter. Les QR codes sont fabriqués dans le navigateur : rien à télécharger.
- Lien « 📱 QR code de cette page » sur chaque page de classe ; lien depuis la page d'accueil.
- Pour les mainteneurs : `python3 outils/qr_liste.py` met à jour la liste après un ajout.

## 16 décembre 2026 · Espace élèves « Mes cours »

- Nouvelle arborescence [`classe/`](classe/) : une page par classe (3PM, CAP 1re et Terminale, 2nde, 1re et Terminale Bac Pro), avec un fil d'Ariane, accessible depuis la page d'accueil.
- Les révisions 3PM déménagent dans [`classe/3PM/revision/`](classe/3PM/revision/) ; l'ancienne adresse redirige.
- **Le défi de la grande échelle** (3PM, Pythagore) : [`classe/3PM/M7_geometrie/defi_echelle/`](classe/3PM/M7_geometrie/defi_echelle/), adapté au téléphone (onglets qui défilent, niveaux empilés, jeu plein écran, aide pour enregistrer le PDF).
- QR codes : [`qr/classe-3pm.png`](qr/classe-3pm.png), [`qr/3pm-defi-echelle.png`](qr/3pm-defi-echelle.png).

## 16 décembre 2026 · Je révise le brevet (3PM)

- **Je révise – 3e prépa-métiers** dans [`revisions/3pm/`](revisions/3pm/) : une page d'accueil et 20 applications (8 maths, 5 physique-chimie, 4 SVT, 3 technologie), utilisables sur iPhone et Android.
- QR code à imprimer : [`qr/revisions-3pm.png`](qr/revisions-3pm.png).

## 15 décembre 2026 · Le crabe et la case-feuille

Ticket [#2](https://github.com/EtienneClaverie/etienneclaverie.github.io/issues/2).

### Tuyo le Plombier
- **Case-feuille 🍃** à côté des opérations : sauter dessous donne le coup de pouce (−1 pt, comme avant). Elle remplace le bouton « Coup de pouce ».
- **Crabe 🦀** qui traverse l'écran de temps en temps (toutes les 10 à 18 secondes environ) : il faut sauter par-dessus. S'il touche Tuyo, la sélection en cours (nombre ou opération) est annulée ; aucun point n'est retiré.

## 15 décembre 2026 · « Presque ! » quand la manche est bloquée

Ticket [#1](https://github.com/EtienneClaverie/etienneclaverie.github.io/issues/1).

### Tuyo le Plombier
- **Écran « Presque ! »** quand il ne reste qu'un nombre différent de la cible, ou qu'aucun calcul ne permet plus de l'atteindre : message encourageant (« Tu n'étais qu'à 1 de la cible »), ou « Chemin bloqué » si l'élève est loin.
- **Trois choix** : recommencer seul, recommencer avec un coup de pouce (−1 pt, barème inchangé) ou annuler le dernier calcul. Au clavier : Entrée, P, Retour arrière ; au doigt : gros boutons.

## 15 décembre 2026 · Applications pour les révisions sur téléphone

Demande d'Etienne : donner aux élèves une app de révision à ouvrir sur leur téléphone (une pièce jointe .html ouverte depuis Pronote ne marche pas sur iPhone).

- Nouvelle section discrète [`revisions/`](revisions/), avec un lien en bas de la page d'accueil.
- **Probabilités – Je révise (CAP)** : 5 étapes (cours court + exercices courts générés à l'infini, coups de pouce 1-2-3, 5 réussites par étape), puis un défi final de 10 questions avec bilan « Je sais… ».
- QR code à imprimer : [`qr/revisions-cap-probabilites.png`](qr/revisions-cap-probabilites.png).

## 10 décembre 2026 · Jouer sur téléphone, ne plus rien perdre

Demande d'Etienne : beaucoup d'élèves veulent ouvrir les jeux chez eux sur leur téléphone ; en classe, un appui sur « Précédent » a déjà effacé une partie.

### Tuyo le Plombier
- **Jouable au doigt** : toucher un bloc fait courir Tuyo jusqu'à lui et sauter dessous. Gros boutons ◀ Sauter ▶ sur écran tactile. Toucher l'écran passe à la manche suivante.
- **Message de guidage lisible sur téléphone** : la consigne en cours s'affiche en gros sous le jeu.
- **Astuce** pour tourner le téléphone à l'horizontale en mode portrait.
- **Sauvegarde automatique** (score, manches réussies, niveau, cible en cours) dans le navigateur de l'élève : « Précédent », fermeture d'onglet ou rechargement ne font plus rien perdre.
- Bouton **🗑 Nouvelle partie** (deux clics pour confirmer) pour repartir de zéro.

### Fractobêtes
- **Carte adaptée au téléphone** : fenêtre de jeu plus haute et cases deux fois plus grandes sur écran étroit.
- **Se déplacer au doigt** : garder le doigt sur la carte du côté où l'on veut aller (en plus des flèches, agrandies).
- **Bouton « Précédent » pendant un combat = fuir** : on reste dans le jeu au lieu de quitter la page.
- **Écran de combat** sans débordement sur téléphone.
- **Sauvegarde automatique** du Fractodex, du score, du journal des captures et des pièges.
- Bouton **🗑 Nouvelle partie** (deux clics pour confirmer).

### Site
- **QR codes** à imprimer sur les fiches compagnon : dossier [`qr/`](qr/).
- Ce journal des améliorations.

## 2026 · Mise en ligne
- Tuyo le Plombier · Défi des opérations.
- Fractobêtes · Attrape-les toutes !
