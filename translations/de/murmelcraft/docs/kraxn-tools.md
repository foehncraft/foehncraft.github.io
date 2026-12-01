---
source_sha256: c7e108e9e11e6e2d276aae618d0c4bd64a1bf246c6d4c18be395d6ca17489b6a
---
# Kraxn-Werkzeuge {#kraxn-tools}

Erzeugt mit `cargo run -p kraxn -- tools --markdown`; ein Test prüft die Datei.
Jedes Werkzeug nimmt JSON entgegen und antwortet mit einem `kraxn.result`-Umschlag:
`kraxn call TOOL --input '{...}'`.

| Werkzeug | Was es tut | Eingabe | Ändert |
|---|---|---|---|
| `system.detect` | Das System, seine Ordner für beide Bereiche, ob Kraxn als Administrator läuft und ob ein Desktop vorhanden ist. | keine | nichts |
| `catalogue.list` | Die Produkte, die Kraxn installiert, mit ihren Programmen und dem, was ein Bau aus dem Quelltext braucht. | keine | nichts |
| `release.list` | Die Releases eines Produkts, das neueste zuerst, und ob jedes eine Datei für dieses System hat. | product: murmelcraft, koflcraft oder foehncraft; offline_dir: ein Ordner mit heruntergeladenen Dateien (optional) | nichts |
| `plan.check` | Prüft einen Plan und liefert seine Schritte, mit Markierung der Schritte, die Administratorrechte brauchen, die gefundenen Werkzeuge (die eines Baus aus dem Quelltext, Python, ffmpeg) und wie jedes fehlende installiert wird (`blocked`, wenn nur du es kannst), dazu `notes` darüber, was eine Offline-Installation auslässt, ohne etwas auszuführen. | plan: der Plan (wie in einer Plan-Datei) | nichts |
| `plan.apply` | Führt einen Plan aus: die fehlenden Werkzeuge, Download, SHA-256-Prüfung (oder, für einen Bau aus dem Quelltext, der Quelltext und cargo, mit der Ausgabe von cargo als Ereignisse), Installation mit Python-venv und Beispielen, Standardversion, PATH, die MCP-Server der KI-Assistenten und ein Startcheck jedes Programms und Servers. | plan: der Plan (wie in einer Plan-Datei) | Dateien |
| `installed.list` | Die installierten Produkte und Versionen eines Bereichs, mit der Standardversion. | scope: user oder system (Standard user); prefix: ein anderes Installationsverzeichnis (optional) | nichts |
| `version.activate` | Macht eine installierte Version zur Standardversion (current, Modul-Dateien, Verknüpfungen). | product; version; scope; prefix (optional) | Dateien |
| `version.remove` | Entfernt eine installierte Version oder, ohne Version, das ganze Produkt; eine andere Version wird zur Standardversion. | product; version (optional: alle); scope; prefix (optional); dry_run: nur die Schritte auflisten | Dateien |
| `assistants.detect` | Die KI-Assistenten, bei denen Kraxn die MCP-Server der Programme eintragen kann (Claude Code, Claude Desktop, ChatGPTs Codex, Gemini CLI), ob jeder auf diesem Rechner ist, seine Einstellungsdatei und die dort eingetragenen Server. | keine | nichts |
| `diag.codes` | Jeder Diagnosecode mit seiner Bedeutung. | keine | nichts |

## Diagnosecodes {#diagnostic-codes}

| Code | Bedeutung |
|---|---|
| `TOOL001` | unbekanntes Werkzeug |
| `TOOL002` | die Eingabe eines Werkzeugs ist nicht gültig |
| `KRX001` | unbekanntes Produkt (nicht im Katalog) |
| `KRX002` | das Release hat keine Datei für dieses System, oder die Version gibt es nicht |
| `KRX003` | ein Download oder die Liste der Releases ist fehlgeschlagen |
| `KRX004` | eine heruntergeladene Datei passt nicht zu ihrer SHA-256-Summe |
| `KRX005` | keine SHA256SUMS.txt führt die Datei auf, sie lässt sich also nicht prüfen |
| `KRX006` | ein Archiv lässt sich nicht lesen oder enthält einen unsicheren Pfad |
| `KRX007` | ein Dateisystem-Schritt ist fehlgeschlagen |
| `KRX008` | ein Schritt braucht Administratorrechte und hat sie nicht bekommen |
| `KRX009` | die Version ist nicht installiert |
| `KRX010` | der Plan ist nicht gültig |
| `KRX011` | das Programm startet nach der Installation nicht |
| `KRX012` | der Offline-Ordner enthält kein Archiv für das Produkt |
| `KRX013` | die Version ist bereits installiert |
| `KRX014` | dieses System wird nicht unterstützt |
| `KRX015` | ein Werkzeug, das der Bau aus dem Quelltext braucht, fehlt, und Kraxn kann es nicht installieren |
| `KRX016` | ein Befehl ist fehlgeschlagen (eine Werkzeuginstallation, der Download des Quelltexts oder von cargo) |
| `KRX017` | ein im Plan genannter KI-Assistent ist nicht auf diesem Rechner |
| `KRX018` | die Einstellungsdatei eines KI-Assistenten lässt sich nicht lesen oder ändern |
