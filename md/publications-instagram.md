# Publications Instagram — Rivers Rock Rouen

_Mis à jour le 30 novembre 2026 — premier post de lancement publié (post carré + Reel)._

> Ton Instagram : tutoiement, direct, percutant (voir `charte-rivers-rock.md`).
> Contact officiel : `riversrockrouen@gmail.com` — site : `riversrock.fr`.

---

## Publication n°1 — Lancement / Présentation

**Format :** post carré 1080 × 1080, un seul visuel.
**Objectif :** poser l'identité (Rouen, 5 musiciens, 16 titres) et amorcer la recherche de dates.

### Légende

> RIVERS ROCK. Rouen. Cinq musiciens. Seize titres.
>
> Reprises rock, pop-rock et indé : d'AC/DC à Radiohead, de Queen aux Pixies. Formé en 2024 au centre Éducation et Formation du Petit-Quevilly. On répète au 106, le long de la Seine — d'où le nom.
>
> On règle le son, on cherche des dates. Bars, salles, festivals, soirées privées : la porte est ouverte.
>
> 📩 riversrockrouen@gmail.com
> 🔗 riversrock.fr
>
> #RiversRock #Rouen #RockRouen #ReprisesRock #MusiqueLive #RockNormandie #GroupeRouen #Le106 #ConcertRouen #SceneLocale

### Texte alternatif (accessibilité)

> Logo Rivers Rock : monogramme RR dans un hexagone orange sur fond noir, avec la mention « Reprises rock — Rouen ».

### Visuel

- Fichier de base : `templates/instagram-post.png` (1080 × 1080, charte Rock Brut), régénéré avec `@riversrockrouen2026` en bas.
- Variante possible : carrousel de 3 visuels — 1) logo + accroche, 2) les cinq prénoms et instruments, 3) setlist des 16 titres.

### Versions animées

| Fichier | Format | Durée | Usage |
|---------|--------|-------|-------|
| `templates/instagram-post-anime.mp4` | 1080 × 1080, H.264, 30 i/s, sans audio | 4 s, boucle | post vidéo carré |
| `templates/instagram-reel-anime.mp4` | 1080 × 1920, H.264, 30 i/s, sans audio | 4 s, boucle | Reel (décliné du post) |
| `templates/instagram-story-anime.mp4` | 1080 × 1920, H.264, 30 i/s, sans audio | 6 s | story |

- Même composition que les PNG : logo tracé segment par segment, « RIVERS ROCK » qui tombe lettre par lettre, sous-titre révélé par balayage, bandeau CTA orange, grain argentique.
- Story : contenu maintenu entre 250 px et 1 670 px de haut pour rester hors de l’interface Instagram (pseudo en haut, barre de réponse en bas). Le Reel garde tout son contenu entre 300 px et 1 390 px, au-dessus de la légende et des boutons.
- Régénération : `python3 scripts/generate_social_motion.py` (ou `--only post`, `--only reel`, `--only story`). Poids actuel : ~1,5 Mo (post), ~2,7 Mo (Reel), ~3,3 Mo (story).
- Instagram ne lit pas les GIF dans le feed : publier les MP4 tels quels, sans musique ajoutée dans le fichier (le son s’ajoute dans l’application).

### Checklist avant publication

- [x] Compte actif : `@riversrockrouen2026` (le compte historique `@riversrock_rouen` a été désactivé le 25/06/2026).
- [x] Visuel régénéré avec le bon handle.
- [x] Publication effectuée le 30/11/2026 : post carré (`instagram-post-anime.mp4`) + Reel (`instagram-reel-anime.mp4`), légende ci-dessus — liens ci-dessous.
- [ ] Mettre `riversrock.fr` en lien de bio (les liens ne sont pas cliquables dans la légende).
- [ ] Vérifier le rendu de la légende sur mobile (les 2 premières lignes sont visibles avant « plus »).

### Publications en ligne

| Format | Date | Lien |
|--------|------|------|
| Post carré | 30/11/2026 | https://www.instagram.com/p/DgYJyrPBzey/ |
| Reel | 30/11/2026 | https://www.instagram.com/reel/DgYJ5Oxhxr-/ |
