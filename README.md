# 🔐 Diceware Wordlist Scrambler (Secure)

> **Outil de mélange cryptographique de listes de mots Diceware** (EFF Large Wordlist) pour la génération de phrases de passe (*passphrases*) mémorisables et à haute entropie.

---

## 🎯 Fonctionnement & Utilité

La méthode **Diceware** consiste à lancer 5 dés à 6 faces pour générer un nombre à 5 chiffres (de `11111` à `66666`, soit $6^5 = 7\,776$ combinaisons possibles) associé à un mot unique du dictionnaire officiel de l'EFF (*Electronic Frontier Foundation*). Une phrase de passe composée de 6 mots offre une entropie d'environ $77.5$ bits, résistante aux supercalculateurs et attaques par dictionnaire.

Ce script permet de :
1. Charger la liste de mots standard de l'EFF (`eff_large_wordlist.txt`).
2. Conserver les identifiants numériques à 5 chiffres.
3. Mélanger aléatoirement les mots associés pour produire une liste dérivée unique et imprévisible (`eff_large_wordlist_shuffled.txt`).

---

## 🏗️ Structure du Dossier

```
Secure/
├── a.py                               # Script Python de mélange de la liste de mots
├── eff_large_wordlist.txt             # Liste originale EFF (7 776 mots avec index 5 dés)
├── eff_large_wordlist_shuffled.txt    # Liste résultante mélangée
└── README.md                          # Documentation technique
```

---

## 🚀 Utilisation

### Exécution
```bash
cd "e:\Reste\PROJET_PERSO\Secure"
python a.py
```
Le fichier `eff_large_wordlist_shuffled.txt` est immédiatement actualisé dans le même dossier.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| Exécution `python a.py` | ✅ Succès | 7 776 lignes mélangées et écrites |
| Intégrité des données | ✅ Validé | Chaque mot est bien associé à son index tabulé |

---

## 🔧 Modifications Récentes Apportées

- **Correction du chemin d'accès (`a.py`)** : Le script pointait auparavant vers un chemin absolu inexistant `E:\Reste\Docs\eff_large_wordlist.txt`, provoquant un crash `FileNotFoundError`. Le chemin a été corrigé pour pointer dynamiquement vers le répertoire du script (`Path(__file__).resolve().parent`).

---

## 🤖 Guide de Reprise pour une IA

Si vous devez faire évoluer cet outil :
1. **Passage au CSPRNG (`secrets`)** :
   - Remplacer le générateur pseudo-aléatoire `random` par `secrets.SystemRandom().shuffle(words)` afin de garantir une entropie cryptographique sécurisée provenant du système d'exploitation (`/dev/urandom` ou `BCryptGenRandom`).
2. **Générateur Direct de Passphrase en Ligne de Commande** :
   - Ajouter un mode CLI `python a.py --generate 6` qui simule directement les lancers de dés et affiche une phrase de passe générée avec calcul de son entropie en bits.
