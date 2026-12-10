from machine import Pin, ADC, PWM
from time import ticks_ms, ticks_diff

# =====================================
# 1. CONFIGURATION ET CALIBRATION
# =====================================

ADC_MAX = 4095
PWM_MAX = 65535

# Valeurs de calibration provisoires (a ajuster avec tes capteurs).
SOL_SEC = 1500
SOL_HUMIDE = 2500
EAU_VIDE = 0
EAU_PLEIN = 2200

# Seuils en pourcentage.
SEUIL_ARROSAGE = 35   # En mode auto, arrose si humidite < 35 %
SEUIL_HUMIDITE = 45   # En mode auto, arrete si humidite >= 45 %
SEUIL_EAU_MIN =  60   # Niveau d'eau minimum pour autoriser la pompe

# Temporisations en millisecondes (non bloquantes).
INTERVALLE_MESURE = 200
INTERVALLE_AFFICHAGE = 1000
ANTI_REBOND = 50
APPUI_LONG = 500
DUREE_ARROSAGE_MAX = 2000
DELAI_STABILISATION = 30000

# Securite pompe : ACTIF_RELAIS = 1 (Active HIGH) ou 0 (Active LOW).
ACTIVER_POMPE = True
ACTIF_RELAIS = 1

# True = teste UNIQUEMENT la pompe 3 s au demarrage. False = projet complet.
TEST_POMPE_SEULE = False

# =====================================
# 2. INITIALISATION DES COMPOSANTS
# =====================================

capteur_humidite = ADC(Pin.board.A0)
capteur_humidite.atten(ADC.ATTN_11DB)

capteur_eau = ADC(Pin.board.A1)
capteur_eau.atten(ADC.ATTN_11DB)

led_verte = Pin(Pin.board.D5, Pin.OUT)
led_verte.value(0)

led_rouge = PWM(Pin(Pin.board.D6))
led_rouge.freq(1000)
led_rouge.duty_u16(0)

# Bouton en PULL_UP (1 = relache, 0 = appuye).
bouton = Pin(Pin.board.D3, Pin.IN, Pin.PULL_UP)

# Relais de la pompe (D7), eteint au demarrage.
relais = None
if ACTIVER_POMPE and ACTIF_RELAIS in (0, 1):
    relais = Pin(Pin.board.D7, Pin.OUT, value=1 - ACTIF_RELAIS)

# =====================================
# 3. FONCTIONS UTILES
# =====================================


def lire_capteur(capteur):
    """Lit la valeur brute d'un capteur ADC sans bloquer en cas d'erreur."""
    try:
        return capteur.read()
    except Exception:
        return None


def convertir(valeur, minimum, maximum):
    """Convertit une lecture brute en pourcentage entre 0 et 100."""
    if valeur is None or minimum == maximum:
        return None
    pourcentage = (valeur - minimum) * 100 / (maximum - minimum)
    return max(0, min(100, pourcentage))


def changer_luminosite(pourcentage):
    """Regle l'intensite de la DEL rouge (0 a 100 %)."""
    pourcentage = max(0, min(100, pourcentage))
    led_rouge.duty_u16(int(pourcentage * PWM_MAX / 100))


def activer_pompe():
    if relais is not None:
        relais.value(ACTIF_RELAIS)
        print("Pompe activee")


def arreter_pompe():
    if relais is not None:
        relais.value(1 - ACTIF_RELAIS)


def texte_pourcentage(valeur):
    return "Erreur" if valeur is None else str(round(valeur, 1)) + " %"


# =====================================
# 4. VARIABLES D'ETAT
# =====================================

mode_auto = True
precedent = bouton.value()
debut_appui = None
demande_manuelle = False
arrosage_manuel_fait = False

debut_pompe = None
dernier_arret = None

dernier_bouton = ticks_ms()
derniere_mesure = None
dernier_affichage = None

sol_brut = None
eau_brute = None
humidite = None
niveau_eau = None
erreur = True
eau_suffisante = False

# =====================================
# 5. PROGRAMME PRINCIPAL
# =====================================

print("Smart Plant demarre - Mode automatique")
if relais is None:
    print("Info : pompe desactivee (configurer ACTIVER_POMPE et ACTIF_RELAIS)")

try:
    if TEST_POMPE_SEULE:
        print("Test pompe seule pendant 3 s (ACTIF_RELAIS =", ACTIF_RELAIS, ")")
        activer_pompe()
        debut = ticks_ms()
        while ticks_diff(ticks_ms(), debut) < 3000:
            pass
        arreter_pompe()
        print("Pompe arretee")
        print("Mettre TEST_POMPE_SEULE = False pour lancer le projet complet.")
    else:
        while True:
            maintenant = ticks_ms()

            # --- Lecture des capteurs ---
            if (
                derniere_mesure is None
                or ticks_diff(maintenant, derniere_mesure) >= INTERVALLE_MESURE
            ):
                derniere_mesure = maintenant
                sol_brut = lire_capteur(capteur_humidite)
                eau_brute = lire_capteur(capteur_eau)

                if sol_brut in (None, 0, ADC_MAX):
                    humidite = None
                else:
                    humidite = convertir(sol_brut, SOL_SEC, SOL_HUMIDE)

                niveau_eau = convertir(eau_brute, EAU_VIDE, EAU_PLEIN)

                erreur = (
                    humidite is None
                    or niveau_eau is None
                    or eau_brute == ADC_MAX
                )
                eau_suffisante = (not erreur) and niveau_eau >= SEUIL_EAU_MIN

            # --- Lecture du bouton ---
            if ticks_diff(maintenant, dernier_bouton) >= ANTI_REBOND:
                dernier_bouton = maintenant
                actuel = bouton.value()

                # Appui detecte.
                if precedent == 1 and actuel == 0:
                    debut_appui = maintenant
                    demande_manuelle = False
                    arrosage_manuel_fait = False

                # Appui long maintenu en mode manuel -> demande d'arrosage.
                if actuel == 0 and debut_appui is not None:
                    if ticks_diff(maintenant, debut_appui) >= APPUI_LONG and not mode_auto:
                        demande_manuelle = True

                # Relachement : appui court = changement de mode.
                if precedent == 0 and actuel == 1 and debut_appui is not None:
                    duree = ticks_diff(maintenant, debut_appui)
                    if duree < APPUI_LONG:
                        mode_auto = not mode_auto
                        print("Mode :", "Automatique" if mode_auto else "Manuel")
                    debut_appui = None
                    demande_manuelle = False
                    arrosage_manuel_fait = False

                precedent = actuel

            # --- Controle de la pompe ---
            if debut_pompe is not None:
                duree_pompe = ticks_diff(maintenant, debut_pompe)
                # Securite : jamais de pompe a sec ou avec capteur en erreur.
                arret_securite = not eau_suffisante
                arret_auto = mode_auto and (
                    humidite is None or humidite >= SEUIL_HUMIDITE
                )
                arret_manuel = (not mode_auto) and (not demande_manuelle)

                if (
                    duree_pompe >= DUREE_ARROSAGE_MAX
                    or arret_securite
                    or arret_auto
                    or arret_manuel
                ):
                    arreter_pompe()
                    print("Pompe arretee")
                    debut_pompe = None
                    dernier_arret = maintenant

            elif mode_auto:
                stabilisation_ok = (
                    dernier_arret is None
                    or ticks_diff(maintenant, dernier_arret) >= DELAI_STABILISATION
                )
                if (
                    relais is not None
                    and eau_suffisante
                    and humidite is not None
                    and humidite < SEUIL_ARROSAGE
                    and stabilisation_ok
                ):
                    activer_pompe()
                    debut_pompe = maintenant

            elif demande_manuelle and not arrosage_manuel_fait:
                arrosage_manuel_fait = True
                if relais is None:
                    print("Arrosage manuel impossible : pompe desactivee")
                elif not eau_suffisante:
                    print("Arrosage manuel refuse : reservoir bas ou erreur capteur")
                else:
                    activer_pompe()
                    debut_pompe = maintenant

            # --- Mise a jour des DEL ---
            led_verte.value(1 if (not erreur and eau_suffisante) else 0)

            if erreur:
                changer_luminosite(100 if (maintenant // 200) % 2 == 0 else 0)
            else:
                changer_luminosite(100 - niveau_eau)

            # --- Affichage console ---
            if (
                dernier_affichage is None
                or ticks_diff(maintenant, dernier_affichage) >= INTERVALLE_AFFICHAGE
            ):
                dernier_affichage = maintenant
                print("------------------------")
                print("Sol :", texte_pourcentage(humidite), "(brut :", sol_brut, ")")
                print("Eau :", texte_pourcentage(niveau_eau), "(brut :", eau_brute, ")")
                print("Mode :", "Automatique" if mode_auto else "Manuel")
                print("Pompe :", "ON" if debut_pompe is not None else "OFF")
                if erreur:
                    print("Alerte : erreur ou capteur sature")
                elif not eau_suffisante:
                    print("Alerte : reservoir bas")
finally:
    arreter_pompe()
    led_verte.value(0)
    led_rouge.duty_u16(0)
    led_rouge.deinit()
