# Contribuer à Origines

## 1. Une seule fois : se préparer

```bash
git config --global user.name "Prénom NOM"
git config --global user.email "adresse-liée-à-votre-compte-github"
git clone https://github.com/ericeures/origines.git
cd origines
```

Envoyez votre identifiant GitHub à RSL pour être ajouté comme collaborateur du dépôt.

## 2. Pour chaque étape : une branche

```bash
git checkout main && git pull
git checkout -b academy/<prenom>/<etape>      # ex. academy/samir/e2-detection-hsv
```

## 3. Où ranger quoi

| Contenu | Emplacement |
|---|---|
| Exercices, notes, essais personnels | `academy/travaux/<prenom>/` |
| Code ROS 2 destiné au rover | `src/<paquet>/` |
| Schémas, PCB, modèles 3D | `hardware/<sujet>/` (KiCad, STEP, Blender, glTF) |
| Rapports d'essais | `docs/essais/AAAA-MM-JJ-<sujet>.md` |

Évitez les fichiers lourds (> 20 Mo) : vidéos et rendus vont dans le dossier partagé RSL, avec un lien dans la *pull request*.

## 4. Des commits lisibles

```
<zone>: ce qui change, en une ligne

Pourquoi, en deux ou trois lignes si utile.
```

Exemples : `perception: ajoute le masque HSV double plage`, `hardware: bilan de puissance v1`.

## 5. Ouvrir la pull request

```bash
git push -u origin academy/<prenom>/<etape>
```

Puis sur GitHub : **Compare & pull request**. Remplissez le modèle (ce qui a été fait, comment le tester, preuve). Une PR = une étape. RSL relit, commente, puis fusionne. **La fusion vaut validation de l'étape.**

## 6. Les règles

- On ne pousse jamais directement sur `main`.
- Une preuve par livrable : capture, courbe, vidéo courte, ou commande à lancer.
- Pas de données personnelles ni de secrets dans le dépôt.
- On dit ce qui ne marche pas. Un échec bien documenté est un bon livrable, et souvent un bon Log.
