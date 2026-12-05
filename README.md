# Rivers Rock — Identité Visuelle

> 📖 **Documentation** : voir [`md/admin.md`](md/admin.md) (administration), [`md/commandes.md`](md/commandes.md) (commandes), [`md/liens-projet.md`](md/liens-projet.md) (URLs)

Rock Brut est l'identité visuelle officielle de **Rivers Rock**, groupe de reprises rock basé à Rouen.

## Charte Rock Brut

| Élément | Valeur |
|---------|--------|
| **Palette** | Noir `#0A0A0A`, Orange `#FF3B00`, Blanc `#FFFFFF` |
| **Logo** | Hexagone double orange+blanc, monogramme RR, hexagone ouvert top-left |
| **Typo** | Anton (titres), Inter Tight (corps), JetBrains Mono (data) |
| **Règles** | Pas d'arrondis, pas de dégradés, pas d'ombres, grain 10% |

## Structure

```
riversrock.fr/
├── index.html              ← Site racine
├── 404.html                ← Page introuvable
├── templates/              ← PNG/HTML/GIF/MP4 réseaux
├── setlist/                ← Setlist interactive (PWA)
├── epk/                    ← Press Kit
├── planning/               ← Planning répétitions
├── propositions/
│   ├── 02-rock-brut/       ← Proposition élue (assets, PDFs, templates)
│   └── vote/               ← Page de vote (archivée)
├── archive/                ← 14 propositions non retenues
├── scripts/                ← 29 générateurs Python
└── md/                     ← Documentation
```

## Déploiement

**Hébergement :** OVH VPS-1 — [riversrock.fr](https://riversrock.fr/)

## Cartes de set

Jeu de 16 cartes **100 × 141 mm (≈ A6)**, recto/verso, pour tirer l'ordre du set en répétition. 4 cartes par feuille A4 avec **5 mm de marge** : la zone non imprimable du Brother (4,2 mm) ne rogne plus les bords et le recto/verso se superpose. Les refrains répétés sont abrégés via `LYRICS_SHORT` dans `scripts/lyrics_extra.py`, ce qui maintient le dos des cartes entre 6 et 7,5 pt.

```bash
python3 scripts/generate_cards.py          # PDF prêt à imprimer en duplex
python3 scripts/generate_cards.py --test   # feuille de contrôle de l'alignement
```

PDF : `propositions/02-rock-brut/assets/pdf/cartes-set-4up.pdf` — réglages d'impression dans [`md/impression-production.md`](md/impression-production.md).

## Visuels Instagram

Templates statiques (`templates/instagram-post.png`, `instagram-story.png`) et versions animées (`instagram-post-anime.mp4`, `instagram-reel-anime.mp4`, `instagram-story-anime.mp4`), en 1080 × 1080 et 1080 × 1920. Textes des publications dans [`md/publications-instagram.md`](md/publications-instagram.md).

```bash
python3 scripts/generate_social.py         # PNG statiques
python3 scripts/generate_social_motion.py  # MP4 animés (post 4 s, story 6 s)
```

## Réseaux

- **YouTube** : [@RiversRockRouen](https://www.youtube.com/@RiversRockRouen)
- **Facebook** : [Rivers Rock Rouen](https://www.facebook.com/people/Rivers-Rock-Rouen/61591462405873/)
- **Instagram** : [@riversrockrouen2026](https://www.instagram.com/riversrockrouen2026)
- **Contact** : riversrockrouen@gmail.com
