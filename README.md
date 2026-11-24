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

Jeu de 16 cartes format tarot (70 × 120 mm), recto/verso, pour tirer l'ordre du set en répétition :

```bash
python3 scripts/generate_cards.py          # PDF prêt à imprimer en duplex
python3 scripts/generate_cards.py --test   # feuille de contrôle de l'alignement
```

PDF : `propositions/02-rock-brut/assets/pdf/cartes-set-rock-brut.pdf` — réglages d'impression dans [`md/impression-production.md`](md/impression-production.md).

## Réseaux

- **YouTube** : [@RiversRockRouen](https://www.youtube.com/@RiversRockRouen)
- **Facebook** : [Rivers Rock Rouen](https://www.facebook.com/RiversRockRouen)
- **Instagram** : @riversrockrouen (appel en cours)
- **Contact** : riversrock_rouen@gmail.com
