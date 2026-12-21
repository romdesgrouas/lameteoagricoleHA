# Integration Home Assistant - La Meteo Agricole

Cette integration personnalisee recupere les previsions publiques depuis `lameteoagricole.net` et expose une entite `weather`, un capteur d'alertes meteo et quelques capteurs compatibles avec la carte Meteo France HACF.

Elle lit la page de previsions a 10 jours configuree, puis suit automatiquement le lien vers la page heure par heure de la meme commune quand il est present.

## Installation

### Avec le Marketplace Home Assistant (2026.11 ou plus recent)

Le Marketplace remplace HACS depuis Home Assistant 2026.11. Le depot public peut etre ajoute par son lien GitHub avant son referencement dans le catalogue.

[Ouvrir le depot dans le Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=romdesgrouas&repository=lameteoagricoleHA&category=integration)

1. Aller dans **Parametres > Marketplace > Ajouter grace a un lien GitHub**.
2. Saisir `https://github.com/romdesgrouas/lameteoagricoleHA` et connecter GitHub si Home Assistant le demande.
3. Ouvrir **La Meteo Agricole** dans le Marketplace et l'installer.
4. Redemarrer Home Assistant.
5. Ajouter **La Meteo Agricole** depuis **Parametres > Appareils et services**.

Pour une installation manuelle existante, faire une sauvegarde puis utiliser le Marketplace pour gerer le meme dossier `custom_components/lameteoagricole`. Conserver l'entree d'integration existante dans Home Assistant.

Le Marketplace telecharge le dossier de l'integration depuis GitHub. Le ZIP manuel n'est pas necessaire pour cette methode.

### Installation manuelle

1. Copier le dossier `custom_components/lameteoagricole` dans le dossier `custom_components` de Home Assistant.
2. Redemarrer Home Assistant.
3. Aller dans **Parametres > Appareils et services > Ajouter une integration**.
4. Chercher **La Meteo Agricole**.
5. Renseigner l'URL :

```text
https://www.lameteoagricole.net/previsions-meteo-agricole/Fains-la-Folie-28150.html
```

On peut aussi saisir seulement le code postal/recherche utilise par l'ancien endpoint :

```text
28150
```

## Entite Home Assistant

L'integration cree une entite de type `weather` et plusieurs entites de type `sensor`.

Exemple :

```text
weather.la_meteo_agricole
sensor.la_meteo_agricole_rain_chance
sensor.la_meteo_agricole_cloud_cover
sensor.la_meteo_agricole_uv
sensor.la_meteo_agricole_weather_alert
```

Le nom exact peut varier selon ton installation. Pour le retrouver :

1. Aller dans **Outils de developpement > Etats**.
2. Chercher `weather.`, `sensor.` ou `la_meteo_agricole`.
3. Remplacer `weather.la_meteo_agricole` et `sensor.la_meteo_agricole_weather_alert` par tes vrais noms d'entites dans les exemples ci-dessous.

## Donnees recuperees

### Etat courant

L'etat courant utilise la premiere prevision horaire disponible quand elle existe.

Champs exposes par l'entite `weather` :

- condition meteo ;
- temperature courante ;
- temperature ressentie ;
- humidite ;
- nebulosite ;
- vitesse du vent ;
- rafales ;
- direction du vent.

### Previsions quotidiennes

Les previsions quotidiennes contiennent :

- date ;
- condition meteo ;
- temperature maximale ;
- temperature minimale ;
- precipitation en mm ;
- probabilite de precipitation ;
- humidite ;
- nebulosite ;
- indice UV ;
- vitesse du vent ;
- rafales ;
- direction du vent.

### Previsions heure par heure

Les previsions heure par heure contiennent :

- date et heure ;
- condition meteo ;
- temperature ;
- temperature ressentie ;
- precipitation en mm ;
- probabilite de precipitation ;
- humidite ;
- nebulosite ;
- vitesse du vent ;
- rafales ;
- direction du vent.

### Capteurs compatibles avec la carte Meteo France HACF

Ces capteurs reprennent les noms attendus par la carte tierce [`hacf-fr/lovelace-meteofrance-weather-card`](https://github.com/hacf-fr/lovelace-meteofrance-weather-card), utilisee sous le type Lovelace `custom:meteofrance-weather-card`.

| Capteur | Donnee |
| --- | --- |
| `sensor.la_meteo_agricole_rain_chance` | Probabilite de precipitation |
| `sensor.la_meteo_agricole_cloud_cover` | Nebulosite |
| `sensor.la_meteo_agricole_uv` | Indice UV |
| `sensor.la_meteo_agricole_weather_alert` | Alertes meteo |

Les capteurs `freeze_chance`, `snow_chance` et `next_rain` ne sont pas crees pour l'instant, car la page publique ne fournit pas de donnees fiables equivalentes pour le gel, la neige et la pluie minute par minute.

### Alertes meteo

Les alertes visibles sur la page La Meteo Agricole sont exposees dans un capteur separe.

Exemple :

```text
sensor.la_meteo_agricole_weather_alert
```

L'etat du capteur correspond au niveau le plus eleve detecte : `Jaune`, `Orange` ou `Rouge`.
S'il n'y a pas d'alerte visible sur la page, l'etat est `Aucune alerte`.

Pour rester compatible avec `custom:meteofrance-weather-card`, tous les attributs d'alerte attendus par la carte sont exposes. Quand aucune alerte n'est active pour un phenomene, sa valeur est `Vert`, ce qui permet a la carte HACF d'afficher l'icone neutre/non coloree. `Vert` est donc une valeur technique de compatibilite, pas une alerte.

Attributs compatibles avec la carte `custom:meteofrance-weather-card` :

| Attribut | Description |
| --- | --- |
| `Vent violent` | Niveau de vigilance vent |
| `Pluie-inondation` | Niveau de vigilance pluie-inondation |
| `Orages` | Niveau de vigilance orages |
| `Inondation` | Niveau de vigilance inondation |
| `Neige-verglas` | Niveau de vigilance neige-verglas |
| `Canicule` | Niveau de vigilance canicule |
| `Grand-froid` | Niveau de vigilance grand froid |
| `Avalanches` | Niveau de vigilance avalanches |
| `Vagues-submersion` | Niveau de vigilance vagues-submersion |

Attributs supplementaires :

| Attribut | Description |
| --- | --- |
| `level` | Niveau le plus eleve detecte |
| `alert_count` | Nombre d'alertes actives detectees |
| `active_alerts` | Liste detaillee des alertes detectees |

### Ephemeride

Ces donnees sont exposees comme attributs de l'entite `weather`.

Soleil :

| Attribut | Description |
| --- | --- |
| `sunrise` | Heure de lever du soleil |
| `sunset` | Heure de coucher du soleil |
| `civil_twilight` | Plage complete du crepuscule civil |
| `civil_twilight_begin` | Debut du crepuscule civil |
| `civil_twilight_end` | Fin du crepuscule civil |
| `nautical_twilight` | Plage complete du crepuscule nautique |
| `nautical_twilight_begin` | Debut du crepuscule nautique |
| `nautical_twilight_end` | Fin du crepuscule nautique |
| `saint_of_day` | Saint du jour affiche dans l'ephemeride |

Lune :

| Attribut | Description |
| --- | --- |
| `moonrise` | Heure de lever de la lune |
| `moonset` | Heure de coucher de la lune |
| `moon_phase` | Phase lunaire actuelle |
| `moon_trend` | Tendance de la phase, par exemple croissante |
| `moon_age` | Age de la lune |
| `moon_illumination` | Illumination en pourcentage |
| `next_new_moon` | Prochaine nouvelle lune |
| `next_first_quarter` | Prochain premier quartier |
| `next_full_moon` | Prochaine pleine lune |
| `next_last_quarter` | Prochain dernier quartier |

## Exemples de cartes Home Assistant

Dans tous les exemples, remplace `weather.la_meteo_agricole` par le vrai nom de ton entite.
Remplace aussi `sensor.la_meteo_agricole_weather_alert` par le vrai nom du capteur d'alertes si tu l'utilises.

### Carte meteo native

```yaml
type: weather-forecast
entity: weather.la_meteo_agricole
forecast_type: daily
show_current: true
show_forecast: true
```

Pour afficher les previsions heure par heure :

```yaml
type: weather-forecast
entity: weather.la_meteo_agricole
forecast_type: hourly
show_current: true
show_forecast: true
```

### Carte Meteo France custom

Si tu utilises la carte [`hacf-fr/lovelace-meteofrance-weather-card`](https://github.com/hacf-fr/lovelace-meteofrance-weather-card), tu peux garder la carte et remplacer les entites par celles de La Meteo Agricole :

```yaml
type: custom:meteofrance-weather-card
entity: weather.la_meteo_agricole
forecast: true
alert_forecast: true
animated_icons: false
details: false
one_hour_forecast: false
current: false
daily_forecast: false
hourly_forecast: false
wind_forecast_icons: false
humidity_forecast: false
hourly_forecast_details: false
detailEntity: sensor.la_meteo_agricole_rain_chance
cloudCoverEntity: sensor.la_meteo_agricole_cloud_cover
rainChanceEntity: sensor.la_meteo_agricole_rain_chance
uvEntity: sensor.la_meteo_agricole_uv
alertEntity: sensor.la_meteo_agricole_weather_alert
```

Les entites suivantes ne sont pas renseignees volontairement :

```yaml
freezeChanceEntity:
snowChanceEntity:
rainForecastEntity:
```

### Carte Markdown pour l'ephemeride

```yaml
type: markdown
content: |
  ## Ephemeride

  **Lever du soleil :** {{ state_attr('weather.la_meteo_agricole', 'sunrise') }}

  **Coucher du soleil :** {{ state_attr('weather.la_meteo_agricole', 'sunset') }}

  **Crepuscule civil :** {{ state_attr('weather.la_meteo_agricole', 'civil_twilight') }}

  **Crepuscule nautique :** {{ state_attr('weather.la_meteo_agricole', 'nautical_twilight') }}

  **Saint du jour :** {{ state_attr('weather.la_meteo_agricole', 'saint_of_day') }}

  ## Lune

  **Lever de la lune :** {{ state_attr('weather.la_meteo_agricole', 'moonrise') }}

  **Coucher de la lune :** {{ state_attr('weather.la_meteo_agricole', 'moonset') }}

  **Phase :** {{ state_attr('weather.la_meteo_agricole', 'moon_phase') }}

  **Age :** {{ state_attr('weather.la_meteo_agricole', 'moon_age') }}

  **Illumination :** {{ state_attr('weather.la_meteo_agricole', 'moon_illumination') }} %
```

### Carte Markdown avec valeurs separees

```yaml
type: markdown
content: |
  ## Details ephemeride

  Lever : {{ state_attr('weather.la_meteo_agricole', 'sunrise') }}
  Coucher : {{ state_attr('weather.la_meteo_agricole', 'sunset') }}

  Civil : {{ state_attr('weather.la_meteo_agricole', 'civil_twilight_begin') }} - {{ state_attr('weather.la_meteo_agricole', 'civil_twilight_end') }}

  Nautique : {{ state_attr('weather.la_meteo_agricole', 'nautical_twilight_begin') }} - {{ state_attr('weather.la_meteo_agricole', 'nautical_twilight_end') }}
```

### Carte Markdown pour les prochaines phases lunaires

```yaml
type: markdown
content: |
  ## Prochaines phases lunaires

  Nouvelle lune : {{ state_attr('weather.la_meteo_agricole', 'next_new_moon') }}

  Premier quartier : {{ state_attr('weather.la_meteo_agricole', 'next_first_quarter') }}

  Pleine lune : {{ state_attr('weather.la_meteo_agricole', 'next_full_moon') }}

  Dernier quartier : {{ state_attr('weather.la_meteo_agricole', 'next_last_quarter') }}
```

### Carte Entities pour l'entite meteo

Cette carte affiche l'etat de l'entite. Les attributs detailles restent visibles en cliquant sur l'entite.

```yaml
type: entities
entities:
  - entity: weather.la_meteo_agricole
    name: La Meteo Agricole
```

## Tester les attributs

Dans **Outils de developpement > Modeles**, tu peux tester :

```jinja2
{{ state_attr('weather.la_meteo_agricole', 'sunrise') }}
{{ state_attr('weather.la_meteo_agricole', 'civil_twilight') }}
{{ state_attr('weather.la_meteo_agricole', 'saint_of_day') }}
{{ state_attr('weather.la_meteo_agricole', 'moon_phase') }}
{{ state_attr('weather.la_meteo_agricole', 'moon_illumination') }}
{{ states('sensor.la_meteo_agricole_weather_alert') }}
{{ states('sensor.la_meteo_agricole_rain_chance') }}
{{ states('sensor.la_meteo_agricole_cloud_cover') }}
{{ states('sensor.la_meteo_agricole_uv') }}
{{ state_attr('sensor.la_meteo_agricole_weather_alert', 'Orages') }}
{{ state_attr('sensor.la_meteo_agricole_weather_alert', 'Canicule') }}
```

Pour voir tous les attributs exposes :

```jinja2
{{ states.weather.la_meteo_agricole.attributes }}
```

## Limites connues

Le site n'offre pas d'API publique documentee. Le parseur depend donc du HTML public et peut necessiter un ajustement si le site change sa structure.

Certaines donnees avancees du site peuvent etre reservees aux abonnes ou absentes selon la commune et la page chargee.
