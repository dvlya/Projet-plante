
# Livrable 1 — Choix et planification du projet

## 1. Présentation du projet

### 1.1 Problématique

L'entretien des plantes nécessite un arrosage régulier et adapté 
à leurs besoins. Un manque d'eau peut entraîner le dessèchement 
de la plante, tandis qu'un excès d'eau peut endommager ses racines.

### 1.2 Solution proposée

Notre projet consiste à réaliser un système d'arrosage intelligent 
avec un Arduino Nano ESP32 programmé en MicroPython.

Le système mesure l'humidité du sol et le niveau d'eau du 
réservoir afin de déterminer si la plante doit être arrosée.

L'utilisateur peut également contrôler l'arrosage manuellement 
à l'aide d'un bouton-poussoir.

### 1.3 Fonctionnalités

- Mesurer l'humidité du sol.
- Mesurer le niveau d'eau du réservoir.
- Déterminer si la terre est sèche.
- Activer automatiquement une pompe à eau.
- Limiter la durée d'arrosage.
- Permettre un arrosage manuel.
- Changer de mode à l'aide d'un bouton.
- Indiquer l'état du système avec deux DEL.
- Détecter les erreurs.
- Empêcher l'arrosage lorsque le niveau d'eau est insuffisant.

## 2. Diagramme fonctionnel

```mermaid
flowchart TD
    A[Capteur humidité du sol A0] --> D[Arduino Nano ESP32]
    B[Capteur niveau eau A1] --> D
    C[Bouton D3] --> D
    D --> E[DEL verte D5]
    D --> F[DEL rouge PWM D6]
    D --> G[Relais D7]
    G --> H[Pompe à eau]
    I[Alimentation externe] --> H
```

## 3. Matériel

| Quantité | Composant | Utilisation |
|---|---|---|
| 1 | Arduino Nano ESP32 | Contrôleur principal |
| 1 | Capteur d'humidité | Mesurer l'humidité du sol |
| 1 | Capteur de niveau d'eau | Surveiller le réservoir |
| 1 | Bouton-poussoir | Contrôler les modes |
| 1 | DEL verte | Indiquer un fonctionnement normal |
| 1 | DEL rouge | Indiquer le niveau d'eau et les erreurs |
| 2 | Résistances  | Protéger les DEL |
| 1 | Module relais | Commander la pompe |
| 1 | Mini-pompe à eau | Arroser la plante |
| 1 | Alimentation externe | Alimenter la pompe |
| 1 | Breadboard | Réaliser les branchements |
| Plusieurs | Fils | Connecter les composants |

### 3.1 Composant nouveau

Le module relais et la pompe à eau constituent les composants 
nouveaux envisagés dans notre projet.

Le relais permet de commander un circuit de puissance à partir 
d'une sortie numérique de l'Arduino.

Leur admissibilité comme composant nouveau reste à confirmer 
avec le professeur.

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

Le système mesure régulièrement l'humidité de la terre.

Lorsque la terre est sèche, le système vérifie le niveau d'eau 
du réservoir.

Si les conditions de sécurité sont respectées, la pompe s'active 
pendant une durée limitée.

Après l'arrosage, le système attend que l'eau se répartisse 
dans la terre avant de recommencer.

### 5.2 Mode manuel

L'utilisateur peut commander la pompe à l'aide du bouton-poussoir.

Les conditions de sécurité restent actives dans ce mode.

| Interaction | Action |
|---|---|
| Appui court | Changer de mode |
| Appui long en mode automatique | Aucune commande manuelle |
| Appui long en mode manuel | Demander l'activation de la pompe |
| Relâchement du bouton | Arrêter l'arrosage manuel |
| Durée maximale atteinte | Arrêter la pompe |
| Bouton maintenu après l'arrêt | Aucun nouvel arrosage |

## 6. Répartition du travail

### Dalia Laifa

- Programmation du capteur d'humidité.
- Calibration de l'humidité.
- Programmation du mode automatique.
- Gestion des modes de fonctionnement.
- Participation aux tests et à l'intégration.

### Loic Petitpas

- Programmation du capteur de niveau d'eau.
- Commande de la pompe.
- Programmation des DEL.
- Participation aux tests et au montage.

### Travail commun

- Montage du circuit.
- Intégration des composants.
- Gestion des erreurs.
- Calibration.
- Documentation.
- Démonstration finale.
