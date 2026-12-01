# Agents

FoehnCraft, KoflCraft und MurmelCraft sind dafür gebaut, ebenso von einem KI-Assistenten bedient zu werden wie von einem Menschen. Jede Aktion der Kommandozeile und des Fensters ist ein registriertes *Werkzeug*, und jedes Programm bietet seine Werkzeuge über das [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) an. Es gibt keinen zweiten, kleineren Satz von Aktionen für Agenten: Was ein Mensch kann, kann ein Assistent, und umgekehrt.

> *„Öffne das FoehnCraft-Ergebnis des Manifold und zeig mir, wie die Luft durch die Box strömt. Gibt es eine Rezirkulation?“*
>
> Der Assistent hat das Ergebnis geöffnet, in der Mitte geschnitten, nach Geschwindigkeit eingefärbt, Pfeile auf den Schnitt gesetzt, zwei Punkte sondiert und mit den Zahlen geantwortet. Elf Werkzeugaufrufe, dieselben, die die Knöpfe des Fensters machen; niemand hat geklickt. ([der Chat](../murmelcraft/chats.md#2-where-does-the-air-go), englisch)

## Ein Server pro Werkzeug

| Programm | Start mit | Der Assistent kann | Anleitung |
|---|---|---|---|
| FoehnCraft | `foehn mcp` | einen Fall prüfen, die Kosten eines Laufs sehen, ihn unter selbst gesetzten Grenzen starten, beobachten und steuern, Zusammenfassung und Verläufe lesen | [Connect an assistant](../foehncraft/agents.md) |
| KoflCraft | `kofl mcp` | eine STL-Datei oder Block-Topologie vernetzen, die Qualität prüfen, Größenquellen und Patches setzen, für den Löser exportieren | [MCP set-up](../koflcraft/m1-usage.md#mcp) |
| MurmelCraft | `murmel mcp` | ein Netz oder Ergebnis öffnen, schneiden, einfärben, sondieren und messen, Bilder und Filme speichern | [The MCP server](../murmelcraft/mcp.md) |

Die drei Server sind unabhängig und teilen Dateiformate, ein Assistent kann also mit KoflCraft vernetzen, mit FoehnCraft rechnen und das Ergebnis mit MurmelCraft ansehen.

## Was in deiner Hand bleibt

Ein Assistent ist Gast in einem Projektordner, nicht Besitzer deines Rechners.

- **Ordner.** Ein Server startet mit den Ordnern, die er lesen, und denen, die er schreiben darf. Außerhalb wird nichts angefasst.
- **Eine Aktionstabelle pro Projekt.** Für jede Art von Aktion (Lauf starten, Kostenschätzung überschreiten, Ergebnisse überschreiben, außerhalb der Wurzeln schreiben) legst du fest, ob sie läuft, vorher fragt oder abgelehnt wird. Ein Host, der nicht fragen kann, lehnt ab.
- **Grenzen sind Pflicht.** Ein Lauf braucht seine Grenzen, eine schlampige Frage kann also keinen außer Kontrolle laufenden Fall starten.
- **Belege und Einschränkungen zuerst.** Jede Antwort trägt, worauf sie beruht und was sie nicht abdeckt. Ein Teilergebnis wird nie als Erfolg dargestellt.
- **Ein Journal.** Jeder Aufruf wird mit seiner typisierten Eingabe aufgezeichnet und lässt sich später ohne Fenster wiederholen (`foehn run --script`).

## Einen anschließen

Drei Schritte, ausführlich in der [Anleitung](../foehncraft/agents.md) (englisch):

1. Gib dem Assistenten einen eigenen Projektordner, mit Kopien der Fälle, an denen er arbeiten soll, und einem leeren Ordner für seine Läufe.
2. Registriere den Server bei deinem Assistenten, zum Beispiel:

    ```
    claude mcp add foehn -- /path/to/foehn mcp \
        --read-root ~/cfd/heatsink --write-root ~/cfd/heatsink/runs
    ```

3. Frag in normaler Sprache.

## Chats und Studien zum Lesen

- [Ein Assistent dimensioniert einen Sprühkühler aus einer Frage](../foehncraft/gallery/runs.md#spray-cooler-chat): Er schreibt den Fall, rechnet ihn dreimal und antwortet mit dem Wasserstrom, der Austrittstemperatur und den Einschränkungen.
- [Ein Assistent fährt eine Studie mit vier Rippenabständen](../foehncraft/gallery/runs.md#heat-sink-study) unter Laufgrenzen und Budget, mit den abgelehnten Aufrufen und einem Journal zum Wiederholen.
- [Vier Chats mit MurmelCraft](../murmelcraft/chats.md): Ist mein Netz gut genug, wohin strömt die Luft, wie groß ist der Druckverlust, zeig mir die Blöcke.
- [Vier Chats mit KoflCraft](../koflcraft/chats.md): ein Rohr mit Blech für FoehnCraft, ein NACA-2412-C-Gitter, der Manifold mit Hexaedern, ein Ofen mit Grenze und Freigabe.

## Aus Daten lernen, ohne KI im Löser

Gelernte Modelle und Messungen können eine Simulation verbessern, während der Löser exakt, reproduzierbar und nachvollziehbar bleibt. Modelle kommen nur als Felder herein, nie als Code, der im Löser läuft.

- **Ein Turbulenzmodell an Messungen korrigieren.** Eine Ensemble-Kalman-Inversion findet für k-ω SST an der rückwärts gerichteten Stufe ein Korrekturfeld aus den Daten von Driver & Seegmiller, ohne Adjungierte: Der Fehler der Wiederanlegelänge halbiert sich (8 % auf 4 %), in etwa 15 Zeilen Python ([Galerie 388d](../foehncraft/gallery/turbulence.md#field-inversion)).
- **Der Löser als Python-Objekt.** n Schritte vorwärts, Felder als NumPy-Arrays lesen und setzen, Schnappschüsse machen; ein wiederhergestellter gibt Bit für Bit dasselbe Ergebnis ([Galerie 388a](../foehncraft/gallery/python.md#solver-as-teacher)).
- **Korrekturfelder.** Ein Faktor β auf die Produktion von k und ein Quellterm je Gleichung, als Ausdruck, Felddatei oder Array. Mit β = 1 ist das Ergebnis bitgleich zum Modell ohne Korrekturen ([Galerie 388b](../foehncraft/gallery/turbulence.md#correction-fields)).
- **Trainingsdaten gleich mit.** Jeder Lauf ist eine HDF5-Probe mit den Feldern, dem Netz als Graph und seiner Herkunft; eine Parameterstudie wird ein Datensatz mit Parquet-Tabelle ([Galerie 388c](../foehncraft/gallery/python.md#dataset-export)).
- **Agents inklusive.** Jeder Schritt ist ein Werkzeug, das der Assistent aufrufen kann.

Alles davon steht in der [Beispielgalerie](../foehncraft/gallery.md) (englisch).

## Was als Nächstes kommt

Als Nächstes soll der Assistent ein besseres Design finden. Diese Arbeitslinien sind nicht fertig, und der Stand jeder wird offen gesagt:

| Linie | Stand heute |
|---|---|
| Adjungierte Gradienten für Strömung und Wärmeübergang | erste Stufe auf `main`; die Lösung folgt. [Der Plan](https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step27-adjoint-solver.md) |
| Topologieoptimierung | geplant, auf einem Brinkman-Dichtefeld, getrieben von der Adjungierten. [Die Strategie](https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step26-design-optimization.md) |
