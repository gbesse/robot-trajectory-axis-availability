# robot-trajectory-axis-availability

## Français

Compter les axes disponibles sans imputer les capteurs manquants.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m robot_trajectory_axis_availability examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Compter les axes disponibles sans imputer les capteurs manquants

### Limites

Diagnostic local sur données fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Count available axes without imputing missing sensors.

Synthetic data; no network access or secret required.

```sh
python -m robot_trajectory_axis_availability examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Count available axes without imputing missing sensors

### Limits

Local diagnostic on bounded supplied data.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Contar ejes disponibles sin imputar sensores faltantes.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m robot_trajectory_axis_availability examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Contar ejes disponibles sin imputar sensores faltantes

### Límites

Diagnóstico local con datos proporcionados y acotados.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/huggingface/lerobot
