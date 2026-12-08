# Livrable 1 — Choix et planification du projet

## 1. Présentation du projet

### 1.1 Problématique

L'entretien des plantes nécessite un arrosage régulier et adapté
à leurs besoins. Un manque d'eau peut entraîner le dessèchement
de la plante, tandis qu'un excès d'eau peut endommager ses racines.

Il n'est pas toujours facile de déterminer quand une plante
doit être arrosée.

### 1.2 Solution proposée

Notre projet consiste à développer un système d'arrosage intelligent
avec un Arduino Nano ESP32 programmé en MicroPython.

Le système mesure automatiquement l'humidité du sol et le niveau
d'eau du réservoir afin de déterminer si la plante doit être arrosée.

L'utilisateur peut également commander l'arrosage manuellement
à l'aide d'un bouton-poussoir.

### 1.3 Fonctionnalités

- Mesurer l'humidité du sol.
- Mesurer le niveau d'eau du réservoir.
- Déterminer si la terre est sèche.
- Arroser automatiquement la plante.
- Permettre un arrosage manuel.
- Limiter la durée d'arrosage.
- Changer de mode avec un bouton-poussoir.
- Indiquer l'état du système avec deux DEL.
- Ajuster la luminosité de la DEL rouge selon le niveau d'eau.
- Détecter les erreurs des capteurs.
- Empêcher l'arrosage lorsque le niveau d'eau est insuffisant.

## 2. Diagramme fonctionnel

```mermaid
flowchart TD
    A[Capteur humidité A0] --> D[Arduino Nano ESP32]
    B[Capteur niveau eau A1] --> D
    C[Bouton-poussoir D3] --> D

    D --> E[DEL verte D5]
    D --> F[DEL rouge PWM D6]
    D --> G[Relais D7]

    G --> H[Pompe à eau]
    I[Alimentation externe] --> H
    H --> J[Arrosage de la plante]
```

## 3. Liste du matériel

| Quantité | Composant | Fonction |
|---|---|---|
| 1 | Arduino Nano ESP32 | Contrôleur principal |
| 1 | Capteur d'humidité du sol | Mesurer l'humidité |
| 1 | Capteur de niveau d'eau | Mesurer l'eau disponible |
| 1 | Bouton-poussoir | Contrôler les modes |
| 1 | DEL verte | Indiquer un état normal |
| 1 | DEL rouge | Indiquer le niveau d'eau et les erreurs |
| 2 | Résistances | Protéger les DEL |
| 1 | Module relais | Commander la pompe |
| 1 | Mini-pompe à eau | Arroser la plante |
| 1 | Alimentation externe | Alimenter la pompe |
| 1 | Breadboard | Réaliser le montage |
| Plusieurs | Fils de connexion | Connecter les composants |

### 3.1 Composant nouveau

Le module relais et la pompe à eau constituent les composants
nouveaux proposés dans notre projet.Le relais permet de commander la pompe à partir d'une sortie
numérique de l'Arduino comme un interupteure tout en utilisant une alimentation externe.

## 4. Attribution des broches

| Composant | Broche Arduino | GPIO | Type |
|---|---|---|---|
| Capteur d'humidité | A0 | GPIO1 | Entrée analogique |
| Capteur de niveau d'eau | A1 | GPIO2 | Entrée analogique |
| Bouton-poussoir | D3 | GPIO6 | Entrée numérique |
| DEL verte | D5 | GPIO8 | Sortie numérique |
| DEL rouge | D6 | GPIO9 | Sortie PWM |
| Relais | D7 | GPIO10 | Sortie numérique |

Le bouton-poussoir a été accepté par le professeur pour
satisfaire l'exigence du capteur numérique.

## 5. Modes de fonctionnement

### 5.1 Mode automatique

Au démarrage, le système est en mode automatique.

Le programme mesure régulièrement l'humidité de la terre
et le niveau d'eau du réservoir.

Lorsque l'humidité est inférieure au seuil de déclenchement
et que le niveau d'eau est suffisant, la pompe s'active.

La pompe s'arrête lorsque :

- La durée maximale d'arrosage est atteinte.
- L'humidité atteint le seuil d'arrêt.
- Le niveau d'eau devient insuffisant.
- Une erreur détectée empêche l'arrosage.

Après l'arrêt, le système respecte un délai de stabilisation
de 30 secondes avant un nouvel arrosage automatique.

### 5.2 Mode manuel

Le mode manuel permet à l'utilisateur de contrôler
l'arrosage à l'aide du bouton-poussoir.

| Interaction | Action |
|---|---|
| Appui court | Changer de mode |
| Appui long en mode automatique | Aucune commande manuelle |
| Appui long en mode manuel | Demander l'arrosage |
| Bouton maintenu | Continuer l'arrosage dans la limite autorisée |
| Bouton relâché en mode manuel | Arrêter l'arrosage |
| Durée maximale atteinte | Arrêter la pompe |
| Bouton toujours maintenu après l'arrêt | Aucun nouvel arrosage |


## 6. Répartition du travail

### Dalia Laifa

- Programmation du capteur d'humidité.
- Calibration de l'humidité.
- Programmation du mode automatique.
- Gestion des modes de fonctionnement.
- Participation à l'intégration et aux tests.

### Loic Petitpas

- Programmation du capteur de niveau d'eau.
- Programmation des DEL.
- Commande du relais.
- Commande de la pompe.
- Participation au montage et aux tests.

### Travail commun

- Montage électronique.
- Intégration des composants.
- Gestion des erreurs.
- Calibration.
- Documentation.
- Démonstration finale.


# Livrable 2 — Tests individuels des composants

## 1. Objectif

L'objectif de ce livrable est de vérifier le fonctionnement
des différents composants avant leur intégration complète.

## 2. Capteur d'humidité du sol

Le capteur d'humidité est connecté à la broche A0.

La classe ADC permet de récupérer une valeur analogique
comprise entre 0 et 4095.

```python
from machine import Pin, ADC

capteur_humidite = ADC(Pin.board.A0)
capteur_humidite.atten(ADC.ATTN_11DB)

print(capteur_humidite.read())
```

La valeur obtenue est ensuite convertie en pourcentage
à partir des valeurs de calibration.

**Résultat :** intégré au programme principal.
La calibration réelle reste à documenter.

## 3. Capteur de niveau d'eau

Le capteur de niveau d'eau est connecté à la broche A1
de l'Arduino Nano ESP32.

Il permet de mesurer la quantité d'eau disponible dans
le réservoir afin d'éviter que la pompe fonctionne à sec.

### Difficultés rencontrées

Lors des premiers tests, le capteur retournait constamment
la valeur maximale de 4095.

Après plusieurs essais, nous avons également constaté que
les valeurs retournées étaient instables et variaient
de manière aléatoire, même lorsque le niveau d'eau
restait inchangé.

### Causes possibles

- Mauvais contact des fils sur la breadboard.
- Alimentation instable du capteur.
- Interférences électriques.
- Capteur défectueux.
- Entrée analogique flottante lorsque le capteur est débranché.

### Conséquences sur le système

Les valeurs instables peuvent entraîner une mauvaise
estimation du niveau d'eau et provoquer une activation
ou un arrêt incorrect de la pompe.

### Solutions envisagées

- Vérifier les branchements et l'alimentation.
- Effectuer plusieurs mesures consécutives.
- Calculer la moyenne des mesures pour réduire les variations.
- Recalibrer le capteur avec différents niveaux d'eau.
- Empêcher l'arrosage lorsqu'une erreur est détectée.

### Résultat

Le capteur retourne des valeurs analogiques, mais celles-ci
ne sont pas suffisamment stables pour déterminer précisément
le niveau d'eau du réservoir.

Une amélioration de la lecture et de la calibration
est nécessaire.


## 4. Bouton-poussoir

Le bouton-poussoir est connecté à D3.

Il utilise une résistance interne PULL_UP.

```python
from machine import Pin

bouton = Pin(Pin.board.D3, Pin.IN, Pin.PULL_UP)

print(bouton.value())
```

| État du bouton | Valeur numérique |
|---|---|
| Relâché | 1 |
| Enfoncé | 0 |

Le programme mesure la durée de l'appui afin de distinguer
un appui court d'un appui long.

**Résultat :** fonctionnel.

## 5. DEL verte

La DEL verte est connectée à D5.

Elle utilise une sortie numérique.

```python
from machine import Pin

led_verte = Pin(Pin.board.D5, Pin.OUT)
led_verte.value(1)
```

| Situation | État de la DEL |
|---|---|
| Aucune erreur et eau suffisante | Allumée |
| Niveau d'eau insuffisant | Éteinte |
| Erreur détectée | Éteinte |

**Résultat :** intégrée au programme principal.
Le résultat du test individuel reste à documenter.

## 6. DEL rouge

La DEL rouge est connectée à D6.

Elle utilise une sortie PWM avec une fréquence de 1000 Hz
et une résolution de 16 bits.

```python
from machine import Pin, PWM

led_rouge = PWM(Pin(Pin.board.D6))
led_rouge.freq(1000)
led_rouge.duty_u16(32768)
```

La méthode duty_u16() accepte des valeurs comprises
entre 0 et 65535.

| Rapport cyclique | Valeur PWM approximative |
|---|---|
| 0 % | 0 |
| 25 % | 16384 |
| 50 % | 32768 |
| 75 % | 49151 |
| 100 % | 65535 |

La luminosité de la DEL rouge augmente lorsque
le niveau d'eau diminue.

| Niveau d'eau | Luminosité de la DEL rouge |
|---|---|
| 100 % | 0 % |
| 75 % | 25 % |
| 50 % | 50 % |
| 25 % | 75 % |
| 0 % | 100 % |
| Erreur détectée | Clignotement rapide |



## 7. Relais

Le relais est connecté à D7.

La configuration actuelle utilise un relais actif HIGH.

```python
ACTIVER_POMPE = True
ACTIF_RELAIS = 1
```

| Signal envoyé | État attendu du relais |
|---|---|
| 0 | Désactivé |
| 1 | Activé |

Le relais est initialisé à l'état désactivé.

```python
relais = Pin(Pin.board.D7, Pin.OUT, value=0)
```

**Difficulté rencontrée :** lors des premiers essais,
le relais ne produisait aucun clic.

**Résultat :** la nouvelle configuration permet
d'autoriser la commande du relais.
La validation électrique reste à documenter.

## 8. Pompe à eau

La pompe est commandée à l'aide du relais.

Elle utilise une alimentation externe adaptée
à sa tension de fonctionnement.

### Branchement du circuit de puissance

| Départ | Destination |
|---|---|
| Positif de l'alimentation | COM du relais |
| NO du relais | Positif de la pompe |
| Négatif de la pompe | Négatif de l'alimentation |
| NC du relais | Non connecté |

Une protection adaptée contre les surtensions du moteur
doit être prévue.

### Test individuel

Le programme possède une option permettant de tester
uniquement la pompe pendant trois secondes.

```python
TEST_POMPE_SEULE = True
```

Cette option est réservée au diagnostic sous surveillance.
Elle ne vérifie pas les conditions normales d'arrosage.

La pompe doit être correctement alimentée et immergée
avant d'effectuer ce test.

Pour utiliser le système complet :

```python
TEST_POMPE_SEULE = False
```



## 9. Résumé des essais

| Composant | Résultat |
|---|---|
| Capteur d'humidité | Intégré |
| Capteur de niveau d'eau | Intégré|
| Bouton-poussoir | Fonctionnel |
| DEL verte | Intégrée, fonctionel |
| DEL rouge | Intégrée,fonctionel |
| Relais | Configuré en actif HIGH |
| Pompe | Commande intégrée |
| Programme principal | Exécuté avec succès sur le matériel |

---
# Livrable 3 – Intégration

## Objectif

Pour ce livrable, nous avons intégré les deux capteurs, le bouton, les DEL et la pompe dans le même programme. Le scénario principal est de détecter que la terre est sèche et de l’arroser automatiquement si le réservoir contient assez d’eau.

## Fonctionnement

- **Mode automatique** : c’est le mode au démarrage. L’ESP32 lit l’humidité du sol et le niveau du réservoir. Si la terre est sèche et que le niveau d’eau est suffisant, le relais active la pompe pour une courte durée.
- **Mode manuel** : un appui court sur le bouton change de mode. En mode manuel, un appui long demande l’arrosage. La pompe s’arrête quand on relâche le bouton ou quand la durée maximale est atteinte. Si le niveau d’eau est trop bas, le programme bloque l’arrosage dans les deux modes.

## Gestion non bloquante

Le programme utilise `ticks_ms()` et `ticks_diff()` pour savoir quand lire les capteurs, mesurer la durée d’un appui et arrêter la pompe. Pendant l’arrosage, la boucle continue donc de lire le bouton et de vérifier le niveau d’eau.

## Premier test complet

| Situation | Résultat observé |
|---|---|
| Mode Auto, terre sèche, assez d’eau | La pompe démarre, puis s’arrête. |
| Appui court, puis appui long en mode Manuel | Le mode change. La pompe démarre si le niveau d’eau le permet et s’arrête au relâchement ou à la limite de durée. |
| Réservoir sous le niveau minimum | Le programme bloque l’arrosage. | 

Lors des premiers essais, les lectures du capteur d’eau variaient même quand le niveau ne changeait pas. Le seuil d’eau minimum reste donc à valider sur le montage final.
# Livrable 4 – Stabilisation et remise finale

## Montage final

Notre projet Smart Plant est un système d’arrosage automatique et manuel pour une plante en pot. Le boîtier de la maquette regroupe l’électronique. Le bouton et les deux DEL restent accessibles sur le dessus. Le réservoir transparent permet de voir l’eau disponible, et un tuyau l’achemine jusqu’au pot.

## Installation et démarrage

1. Brancher l’Arduino Nano ESP32 au port USB et ouvrir l’environnement MicroPython utilisé en classe.
2. Copier le fichier `main.py` testé sur la carte. Vérifier que `TEST_POMPE_SEULE` est à `False` pour lancer le programme complet.
3. Placer la sonde d’humidité dans la terre et préparer le réservoir. Redémarrer la carte : Smart Plant démarre en mode automatique.
4. Appuyer brièvement sur le bouton pour changer de mode. En mode manuel, maintenir le bouton pour demander l’arrosage.

## Calibration et gestion des erreurs

Nous convertissons les lectures brutes des capteurs en pourcentages à partir de mesures de référence : terre sèche et humide, réservoir vide et plein. Les valeurs finales utilisées sont celles du `main.py` testé sur la carte.

Le programme bloque l’arrosage si le niveau d’eau est trop bas ou si une erreur de lecture est détectée. Il limite aussi la durée de fonctionnement de la pompe. La DEL rouge clignote lorsqu’une erreur de capteur est détectée.

**Limite connue :** le capteur de niveau d’eau a donné des valeurs variables pendant nos premiers essais. Le seuil de sécurité doit être vérifié avec le réservoir de la maquette.

## Démonstration et vidéo de secours

- **Scénario normal :** avec la terre sèche et assez d’eau, montrer le démarrage et l’arrêt de la pompe en mode automatique. Montrer ensuite le passage en mode manuel avec le bouton.
- **Situation limite :** avec un niveau d’eau insuffisant, montrer que le programme refuse d’activer la pompe.
- **Vidéo de secours (2 minutes maximum) :** [Ajouter le lien vers la vidéo ici]

## Contributions principales

- **Dalia :** capteur d’humidité du sol, mode automatique et gestion des modes.
- **Loic :** capteur de niveau d’eau, DEL, relais et pompe.
- **Ensemble :** intégration des composants, maquette, essais et documentation.


## Utilisation de l'IA

Nous avons utilisé ChatGPT pour nous aider à rédiger la documentation du projet et à corriger les erreurs dans notre code MicroPython.
