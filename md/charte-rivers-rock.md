# Charte Graphique — Rivers Rock (Rock Brut)

**Identité officielle :** Rock Brut — proposition n°2, retenue le 24 juin 2026.
**Concept :** l'énergie rock brute, le patrimoine industriel rouennais, la puissance et l'impact.

> Ce document remplace la charte « Scène & Vintage » (juin 2026), conservée dans
> [`archive/03-scene-vintage/`](../archive/03-scene-vintage/).
> Source de vérité programmatique : `scripts/palette.py` → `ROCK_BRUT` (alias `ACTIVE`).

---

## Identité

Groupe rouennais. Reprises rock, pop-rock, rock indé et alternatif.
Cinq musiciens, seize titres, un set d'environ 1 heure.

**Origine du nom :** la Seine qui coule derrière le 106 (lieu de répétition).

---

## Palette couleurs

| Rôle | Couleur | Hex | Usage |
|------|---------|-----|-------|
| **Primaire** | Noir profond | `#0A0A0A` | Fond principal, aplats |
| **Accent** | Orange pur | `#FF3B00` | Signalétique, titres, boutons, traits |
| **Texte** | Blanc pur | `#FFFFFF` | Texte sur fond sombre, contrastes |
| **Secondaire** | Vert d'eau | `#4A9B8E` | Accent tertiaire, marqueurs secondaires |
| **Fond carte** | Gris foncé | `#222222` | Cartes, panneaux, tons adaptés |
| **Neutre** | Gris acier | `#8C9196` | Texte secondaire, données, filets |

### Règles d'emploi

- **Un seul accent principal :** `#FF3B00`. Ne pas introduire d'autre orange.
- **Aplats uniquement** : aucun dégradé, aucun fondu de couleur.
- Le vert d'eau et le gris acier restent **minoritaires** (informations, données).
- Sur fond clair (impression N&B), utiliser noir + blanc ; l'orange est alors
  réservé aux grands aplats et aux titres.

### Contrastes (WCAG 2.1, indicatifs)

| Combinaison | Ratio | Niveau |
|-------------|-------|--------|
| Blanc `#FFFFFF` sur noir `#0A0A0A` | ≈ 19,8:1 | AAA |
| Blanc sur gris foncé `#222222` | ≈ 15,9:1 | AAA |
| Orange `#FF3B00` sur noir `#0A0A0A` | ≈ 5,5:1 | AA (texte courant) |
| Vert d'eau `#4A9B8E` sur noir | ≈ 6,0:1 | AA |
| Gris acier `#8C9196` sur noir | ≈ 6,2:1 | AA |
| Orange sur blanc `#FFFFFF` | ≈ 3,6:1 | AA grands textes uniquement |

> Vérifier systématiquement le rendu final : les valeurs ci-dessus sont
> calculées sur les couleurs pures, sans grain ni transparence.

---

## Typographie

| Usage | Police | Poids | Taille repère |
|-------|--------|-------|---------------|
| **Titres / Logo** | Anton | Regular | 48–140 pt (héro, affiche) |
| **Corps / Badges** | Inter Tight | Light 300, Regular 400 | 12–18 pt |
| **Données / Footer** | JetBrains Mono | Regular | 10–14 pt |

- **Anton** : titres en capitales, tracking large (2–4 pt), jamais en corps de texte.
- **Inter Tight** : texte courant, interlignage 1.6–1.7.
- **JetBrains Mono** : dates, horaires, BPM, mentions techniques, footer.

### Substitutions

| Police | Remplaçants |
|--------|-------------|
| Anton | Oswald, Impact |
| Inter Tight | Inter, Open Sans |
| JetBrains Mono | Fira Code, Courier New |

---

## Logo / Marque

### Construction

Le logo s'inscrit dans une grille de **100 × 100 unités** (1 U = 4 px).

- **Hexagone extérieur** : cercle circonscrit r = 54 U, rotation 30°, trait orange `#FF3B00`.
- **Hexagone intérieur** : réduction à 80 % (r = 43 U), trait blanc `#FFFFFF`.
- **Monogramme RR** : Anton 32 U, centré optiquement
  (R gauche à x = 42, R droit à x = 59, décalage +1 U).
- **Hexagone ouvert** en haut à gauche (signature de la marque).
- **Chevron décoratif** sous le monogramme.
- **Zone de protection** : 8 U de chaque côté.
- **Taille minimale d'impression** : 15 mm de large.

### Variantes

| Variante | Fichier | Usage |
|----------|---------|-------|
| Standard couleur | `logo.svg` | Usage principal |
| Monochrome | `logo-mono.svg` | Fond blanc ou noir, impression N&B |
| Icône seule | `logo-icon.svg` | Favicon, avatar, watermark, petit format |
| Compact | `logo-compact.svg` | En-têtes, signatures, cartes de visite |
| Watermark | `logo-watermark.svg` | Vidéos, overlays (30 % d'opacité) |

Fichiers sources : `propositions/02-rock-brut/assets/`.

### Règles d'usage

| Règle | Description |
|-------|-------------|
| **Ne pas déformer** | Jamais d'étirement, de compression ni de torsion. Utiliser le SVG source. |
| **Ne pas recolorier** | Couleurs fixes, sauf variante monochrome dédiée. |
| **Ne pas pivoter** | Pas d'inclinaison ni de retournement. |
| **Pas d'effets ajoutés** | Aucune ombre, aucun dégradé, aucun contour non prévu. |
| **Tailles minimales** | Icône : ∅30 px écran / 10 mm print. Logo complet : 60 px écran / 20 mm print. |
| **Fonds interdits** | Contraste logo/fond < 3:1 (WCAG AA). |
| **Accompagnement** | Toujours associé au texte « RIVERS ROCK » (sauf icône/avatar). |

---

## Éléments graphiques

- **Chevrons et lignes brisées** : angles vifs uniquement, aucune courbe, aucune vague.
- **Aucun arrondi** : rayons de carte = 0, boutons et badges à angles droits.
- **Aucune ombre portée** : la profondeur vient du contraste, pas des effets.
- **Aplats uniquement** : pas de dégradés, pas de halos, pas de glow.
- **Grain argentique 10 %** : appliqué sur tous les fonds (noir, orange, gris).
- **Badges pictogram** : carré orange plein, bord blanc épais, numéro blanc.
- **Bandes horizontales fines** : séparateurs de sections (1–4 px).
- **Photos** : noir & blanc contrasté, grain visible, recadrage serré.
- **Textures d'ambiance** : métal, brique, béton, affiches punk/rock.

---

## Tons & voix

| Canal | Ton |
|-------|-----|
| Réseaux sociaux | Agressif, direct, percutant |
| Affiches / Flyers | Impact, brut, sans compromis |
| Communication interne | Amical, passionné |
| Site / EPK | Sobre, factuel, énergique |

Tutoiement sur les réseaux, vouvoiement institutionnel dans l'EPK.

---

## Applications

### Site web — `index.html`

- **Dark mode uniquement**, fond `#0A0A0A`, accent `#FF3B00`.
- Héro plein écran (canvas particules), titre Anton en capitales.
- Sections : **Groupe**, **Concerts**, **Musique**, **Contact**.
- Séparateurs en bandes orange, hover brusque (changement de couleur instantané).
- Généré depuis `propositions/02-rock-brut/assets/index.html` par
  `scripts/generate_site.py` (`python3 scripts/generate_all.py --config rock-brut --site-only`).
- Hébergement : OVH VPS-1 → [riversrock.fr](https://riversrock.fr).

### Setlist interactive — `setlist/index.html`

- PWA installable, dark mode, mode concert (plein écran, titres joués grisés).
- 16 entrées, numéros, artistes, titres, BPM, durée estimée.
- Source des données : `scripts/setlist_data.py`.
- Accent aligné sur `#FF3B00` (corrigé le 24 novembre 2026).

### EPK — `epk/index.html`

- Press kit une page : bio, membres, répertoire, contacts, liens.
- Même palette, typographie Anton / Inter Tight / JetBrains Mono.

### Planning — `planning/index.html`

- Planning de répétitions, style fiche technique roadie.
- Tableaux à angles droits, données en JetBrains Mono.

### Cartes de set — `cartes-set-rock-brut.pdf`

- 16 cartes format tarot **70 × 120 mm**, 4 par feuille A4, recto-verso.
- **Recto** : numéro, artiste, titre, BPM, mention « 1 ton en dessous » le cas échéant.
- **Verso** : paroles de la chanson.
- Repères de coupe, marge de sécurité 3 mm, aucun bord perdu.
- Versos imposés automatiquement selon le sens du duplex (`--binding long|short`).
- Généré par `scripts/generate_cards.py` → `propositions/02-rock-brut/assets/pdf/cartes-set-rock-brut.pdf`.
- Paroles complémentaires : `scripts/lyrics_extra.py`.

### Réseaux sociaux — `templates/`

| Fichier | Format | Usage |
|---------|--------|-------|
| `instagram-post.png` | 1080 × 1080 | Post carré |
| `instagram-story.png` | 1080 × 1920 | Story |
| `facebook-banner.png` | 1640 × 624 | Bannière page (upload Facebook) |
| `facebook-cover-851x315.png` | 851 × 315 | Couverture affichée (desktop) |
| `youtube-banner.png` | 2560 × 1440 | Bannière chaîne |
| `avatar.png`, `avatar-transparent.png` | 500 × 500 | Profils |
| `monogramme-rr.png` | 500 × 500 | Favicon, watermark |
| `tshirt-mockup.png` | 1200 × 1600 | Mockup merchandising |

Génération : `scripts/generate_social.py`, `generate_banners.py`,
`generate_avatar.py`, `generate_tshirts.py`.

### Impression — `propositions/02-rock-brut/assets/pdf/`

| Support | Fichier |
|---------|---------|
| Setlist A4 | `setlist-rock-brut.pdf` |
| Affiche A4 | `poster-rock-brut.pdf` |
| Flyer A6 | `flyer-rock-brut.pdf` |
| Stickers ∅80 mm | `stickers-rock-brut.pdf` |
| T-shirt (planche + repères) | `tshirt-rock-brut.pdf` |
| Fiche technique sérigraphe | `t-shirt-techsheet.pdf` |
| Carte de visite | `business-card.pdf` |
| Plan de scène | `stage-plot.pdf` |

Chaque fichier existe en version **CMYK** pour l'imprimeur
(`*-cmyk.pdf`, via `scripts/convert_to_cmyk.py`).

### Vidéo et overlays — `propositions/02-rock-brut/assets/templates/`

- `logo-animated-rock-brut.html` — logo animé (rendu MP4 via `scripts/render_animation.py`).
- `intro-bumper.html`, `outro-bumper.html`, `reel-short.html`.
- `lowerthird.png`, `watermark-100x100.png`, `watermark-200x200.png`.

### Signatures email — `templates/`

- `email-signature.html` + déclinaisons PNG (générique et 5 membres).
- Logo compact, nom en JetBrains Mono, lien `riversrock.fr` en orange.

---

## Correspondances avec l'ancienne charte

Les anciens jetons restent mappés dans `scripts/palette.py` pour compatibilité
des générateurs, mais ne doivent plus être utilisés dans les nouveaux documents :

| Ancien jeton (Scène & Vintage) | Valeur Rock Brut |
|-------------------------------|------------------|
| `bleu_seine`, `bleu` | `#0A0A0A` (noir) |
| `terracotta` | `#FF3B00` (orange) |
| `or_vieilli` | `#FFFFFF` (blanc) |
| `vert_eau` | `#4A9B8E` (inchangé) |
| `teal_profond`, `vert_repere`, `blanc_casse` | `#222222` (gris foncé) |

---

## Fichiers sources

- `propositions/02-rock-brut/charte-graphique.md` — charte détaillée (construction, règles).
- `propositions/02-rock-brut/charte-graphique-02-rock-brut.pdf` — version PDF diffusable.
- `propositions/02-rock-brut/spec.md` — brief de la proposition retenue.
- `propositions/02-rock-brut/assets/` — logos SVG, PDF et templates.
- `scripts/palette.py` — palette et jetons (`ROCK_BRUT`, `ACTIVE`).
- `scripts/generate_*.py` — générateurs (print, réseaux, site, vidéo).
- `scripts/generate_cards.py` — cartes de set tarot recto/verso.
- `scripts/lyrics_extra.py` — paroles des titres hors `generate_lyrics.py`.
- `archive/03-scene-vintage/` — ancienne charte, conservée pour historique.

---

*Document réécrit le 24 novembre 2026 pour aligner la charte sur le README
et sur l'identité Rock Brut. Version précédente : « Scène & Vintage » (24 juin 2026).*
