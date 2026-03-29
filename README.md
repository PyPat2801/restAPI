# REST API Grundlagen - Miniprojekt

Dieses Projekt dient dem Verständnis von REST (Representational State Transfer) und der Funktionsweise von APIs.

## Was ist REST?
REST ist ein Architekturstil für verteilte Systeme, der häufig in der Webentwicklung eingesetzt wird. Eine REST-API nutzt HTTP-Anfragen, um Daten zu verarbeiten (CRUD-Operationen):

- **GET**: Daten abrufen
- **POST**: Neue Daten erstellen
- **PUT/PATCH**: Vorhandene Daten aktualisieren
- **DELETE**: Daten löschen

## Projektstruktur
- `main.py`: Eine einfache FastAPI-Anwendung als Beispiel.
- `data.json`: (Geplant) Ein kleiner Datenspeicher für unsere Ressourcen.

## Erste Schritte
1. Installiere FastAPI: `pip install fastapi[all]`
2. Starte den Server: `uvicorn main:app --reload`
3. Öffne die Dokumentation: `http://127.0.0.1:8000/docs`