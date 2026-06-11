# monitoring-server

[English](README.md) | **Français**

> 🎓 Projet de groupe — cours DevOps, Télécom Saint-Étienne (IMT Mines-Télécom). Miroir du GitLab de l'école.

Serveur de supervision système léger construit avec **FastAPI**. Il collecte des métriques temps réel (CPU, RAM, disque, réseau) et les expose via une API REST. Conçu pour tourner en conteneur Docker autonome :

```sh
docker run -p 8000:8000 parzyval54/monitoring_server:latest
```

L'API est disponible sur http://localhost:8000 (Swagger : `/docs`).

Le pipeline CI (lint `ruff`, tests, couverture, build) publie automatiquement l'image sur Docker Hub à chaque merge sur `main`. Voir le [README anglais](README.md) pour la documentation complète (installation locale, configuration, endpoints).
