# Rivers Rock — Accès réseaux sociaux

## 📧 Email

| Service | Identifiant | Mot de passe |
|---------|-------------|--------------|
| **Gmail** | `riversrockrouen@gmail.com` | `dans Vaultwarden` |

> Utilisé pour : YouTube, Instagram, Facebook, contact groupe

---

## 🎵 YouTube

| Champ | Valeur |
|-------|--------|
| **Chaîne** | Rivers Rock Rouen |
| **Handle** | `@RiversRockRouen` |
| **Lien** | `https://www.youtube.com/@RiversRockRouen` |
| **Email lié** | `riversrockrouen@gmail.com` |

---

## 📸 Instagram

| Champ | Valeur |
|-------|--------|
| **Pseudo** | `@riversrockrouen2026` |
| **Lien** | `https://www.instagram.com/riversrockrouen2026` |
| **Email lié** | `riversrockrouen@gmail.com` |
| **Statut** | ✅ **Actif — suspendu le 02/12/2026, rétabli le même jour après appel** |

> Le compte historique `@riversrock_rouen` a été désactivé par Instagram le
> 25/06/2026. Le compte actif `@riversrockrouen2026` a été suspendu le
> 02/12/2026 puis rétabli après réexamen. Sécurisation à faire : mot de passe
> unique dans Vaultwarden, 2FA par application, vérification des sessions
> actives et codes de secours.

### Séparation des identités numériques

Un même numéro de téléphone utilisé pour le perso, le professionnel et
l’association relie les comptes entre eux : si l’un est suspendu, les autres
deviennent plus fragiles. Cible recommandée :

| Usage | Email | Téléphone | 2FA |
|-------|-------|-----------|-----|
| Personnel | boîte personnelle | numéro personnel | application TOTP |
| PHAENNA | adresse du domaine pro | numéro pro dédié | application TOTP |
| Rivers Rock | `riversrockrouen@gmail.com` | numéro association dédié | application TOTP |

- Un email et un numéro **propres à chaque entité**, jamais partagés entre
  perso et association.
- Privilégier un **second SIM/eSIM réel** (opérateur classique) pour
  l’association ; les numéros virtuels/VoIP sont souvent refusés par Instagram.
- Activer la **2FA par application** (TOTP) plutôt que par SMS, avec les codes
  de secours dans Vaultwarden.
- Utiliser **Meta Business Suite** avec un portefeuille distinct par entité,
  et ajouter les personnes comme administrateurs, sans partager les mots de
  passe.
- Ne pas réutiliser le même numéro qu’un compte déjà désactivé pour vérifier un
  nouveau compte.

### Ligne mobile dédiée — piste eSIM (relevé du 02/12/2026)

Objectif : un numéro réel, français, pas un numéro virtuel/VoIP, sur une
deuxième ligne eSIM, pour l’association uniquement (2FA Instagram/Google,
appels et SMS de contact).

| Offre | Prix | Data / appels | eSIM | Remarques |
|-------|------|---------------|------|-----------|
| **Free Forfait 2€ + Booster 1 Go** | **2 €/mois** | 1 Go, appels illimités en France, SMS/MMS illimités | Oui, 10 € une fois | Opérateur de réseau (MNO), prix stable après la 1ʳᵉ année, sans engagement |
| B&YOU 1 Go | 1,99 €/mois | 1 Go, appels/SMS illimités | Annoncée | 5G en option +3 €/mois ; offre petite série, disponibilité à confirmer au panier |
| Lebara 50 Go | 6,99 €/mois | 50 Go, appels/SMS illimités | Oui, gratuite | MVNO, prépayé 30 jours |
| Lyca Mobile 60 Go | 7,99 €/mois | 60 Go, appels/SMS illimités | Oui, gratuite | MVNO, prépayé 30 jours |
| RED by SFR 40 Go | 9,99 €/mois | 40 Go, appels/SMS illimités | Oui | Promo, sans engagement |

**Choix retenu : Free Forfait 2€ avec le Booster 1 Go (0 €/mois) et une
eSIM.** C’est le moins cher au total (34 € la première année, 24 €/an ensuite),
c’est un opérateur de réseau et non un MVNO, le prix ne bouge pas après un an,
et les SMS de vérification y sont fiables. Le Booster 1 Go ajoute 1 Go et les
appels illimités sans changer le prix. Pas besoin de data pour cette ligne :
le Go inclus sert uniquement de secours.

Téléphone : **Samsung Galaxy Z Fold6**, compatible eSIM + nano-SIM en
simultané. Vérifier dans *Paramètres → À propos du téléphone* que la référence
est bien européenne (`SM-F956B`) : les variantes Hong Kong / Taïwan / Chine
(`SM-F9560`) n’ont pas d’eSIM.

Commande :

- [ ] Souscrire sur `free.fr` → Forfait 2€, en choisissant le format **eSIM**
      (10 € une fois) et le **Booster 1 Go** (0 €/mois).
- [ ] Titulaire : association Rivers Rock, email `riversrockrouen@gmail.com`,
      IBAN de l’association si disponible.
- [ ] Activer l’eSIM depuis l’Espace Abonné → *Ma SIM* → *Ma eSIM*, scanner le
      QR code depuis un autre écran.
- [ ] Nommer la ligne « Rivers Rock », la garder en SIM secondaire (data et
      voix par défaut sur la ligne perso), changer le PIN `1234`.
- [ ] Tester un appel entrant et un SMS entrant depuis le numéro perso.
- [ ] Ajouter le numéro à Instagram, valider le SMS, activer la 2FA TOTP, puis
      retirer l’ancien numéro personnel.
- [ ] Noter le numéro et l’identifiant Free dans Vaultwarden (jamais dans ce
      fichier).

---

## 👍 Facebook

| Champ | Valeur |
|-------|--------|
| **Page** | Rivers Rock Rouen |
| **Lien** | `https://www.facebook.com/people/Rivers-Rock-Rouen/61591462405873/` |
| **ID** | `61591462405873` |
| **Statut** | ✅ Page active (vérifiée le 02/12/2026) |
| **Administré par** | Compte personnel du groupe |

> L’ancien lien `facebook.com/RiversRockRouen` ne correspond à aucune page : ne
> plus le diffuser. Utiliser uniquement l’URL ci-dessus, reprise dans le site
> (`sameAs` + pied de page) et dans l’EPK.

**Ressources prêtes :** photo de profil `templates/avatar.png` (500 × 500),
couverture `templates/facebook-banner.png` (1640 × 624, à uploader) et
`templates/facebook-cover-851x315.png` (851 × 315, rendu desktop). Le logo, le
titre et le sous-titre tiennent dans la zone centrale 640 × 360, donc rien
n’est rogné sur mobile.

---

## 🌐 Sites

| Ressource | URL |
|-----------|-----|
| **GitHub Pages** | `https://riversrock.fr/` |
| **Comparaison propositions** | `https://riversrock.fr/propositions/index.html` |
| **Setlist interactive** | `https://riversrock.fr/setlist/` |

---

## 📝 À publier (Facebook)

Les 5 posts de lancement sont prêts dans :
```
md/publications-facebook.md
```

Ils contiennent les infos du premier concert : **SAM 26 JUIN — Montigny — Soirées Nocturnes — 19h30**
