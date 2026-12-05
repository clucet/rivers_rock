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

### Ligne mobile dédiée — Orange (ouverte le 04/12/2026)

Objectif : un numéro réel, français, pas un numéro virtuel/VoIP, dédié à
l’association (2FA Instagram/Google, appels et SMS de contact).

**Ligne ouverte :** **Orange — 2 h d’appels + 1,1 Go, 2 €/mois** (à confirmer
sur la facture). Le forfait suffit pour les SMS de vérification et les appels
courts ; le Go sert de secours, pas de data principale.

#### À vérifier et régulariser

- [ ] **Titulaire** : la ligne est-elle au nom de l’association Rivers Rock ou
      d’une personne physique ? Si elle est au nom d’un membre, écrire une
      convention de mise à disposition (le numéro reste affecté à
      l’association) et prévoir le transfert au nom de l’association après le
      RNA.
- [ ] **Prix après promotion** : noter la durée de l’offre à 2 €/mois et le
      tarif ensuite ; vérifier l’engagement et les frais de mise en service.
- [ ] **SMS** : vérifier que les SMS entrants sont gratuits et que les SMS
      sortants sont inclus ou facturés à un prix acceptable (2FA).
- [ ] **eSIM ou SIM physique** : si eSIM, vérifier la compatibilité du
      Samsung Galaxy Z Fold6 (`SM-F956B`) ; sinon, garder la SIM dans un
      emplacement secondaire.
- [ ] **Facture et contrat** : classer dans le dossier association (`600`), au
      nom du titulaire ; le numéro et l’identifiant client vont dans
      Vaultwarden, jamais dans ce fichier public.
- [ ] **Test** : appel entrant, SMS entrant, SMS sortant, data.
- [ ] **2FA** : ajouter le numéro au compte Instagram et au compte Google de
      l’association, valider le SMS, activer la 2FA TOTP, puis seulement
      retirer l’ancien numéro personnel. Garder les codes de secours dans
      Vaultwarden.
- [ ] **Comptabilité** : conserver les factures ; si la ligne est au nom d’une
      personne, l’association la rembourse sur justificatif après le RNA.

> Le comparatif Free / B&YOU / Lebara / Lyca / RED du 02/12/2026 est obsolète :
> la ligne a finalement été ouverte chez Orange.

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
