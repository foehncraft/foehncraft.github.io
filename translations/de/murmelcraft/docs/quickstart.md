---
source_sha256: c8188207c7e455bd8c06404039dd43b406200f6ee344df7f24d06c657fc259d2
---
# Schnellstart: heißes Wasser mischt sich mit kaltem {#quick-start-hot-water-mixes-into-cold-water}

In etwa einer halben Stunde bringst du eine Rohrverzweigung von der STL-Datei
bis zum Bild der Strömung. Heißes Wasser (60 °C) kommt durch einen seitlichen
Abzweig in ein Rohr mit kaltem Wasser (20 °C). Du siehst, wohin der heiße
Strahl strömt, wie er sich mischt und wie warm die Wand wird.

![Stromlinien des heißen Wassers, eingefärbt nach der Temperatur: Sie kommen durch den Abzweig, biegen ins Rohr ein und mischen sich](images/quickstart/chat-mixing.jpg)

Drei Programme arbeiten nacheinander. Jedes hat seine eigene Seite in diesem
Schnellstart, und MurmelCraft ist der erste und der letzte Schritt (die Seiten
von KoflCraft und FoehnCraft sind auf Englisch):

| Schritt | Programm | Was geschieht | Seite |
|---|---|---|---|
| 1 | **MurmelCraft** | du benennst die Öffnungen und Wände der STL | [unten](#1-name-the-openings) |
| 2 | **KoflCraft** | füllt das Rohr mit Zellen (25 s) | [Schnellstart von KoflCraft](https://github.com/chiefenne/KoflCraft/blob/main/docs/quickstart.md) |
| 3 | **FoehnCraft** | berechnet Strömung und Temperatur (etwa 1 min) | [Schnellstart von FoehnCraft](https://github.com/chiefenne/Foehncraft/blob/main/docs/quickstart.md) |
| 4 | **MurmelCraft** | du siehst dir das Ergebnis an | [unten](#3-look-at-the-result) |

[Teil A](#part-a-by-hand) macht es von Hand. [Teil B](#part-b-with-an-ai-assistant)
macht dasselbe mit einem KI-Assistenten, der das Programm für dich bedient.
Wenn ein Schritt nicht klappt, sieh unter
[Wenn etwas schiefgeht](#if-something-goes-wrong) nach.

## Bevor du anfängst {#before-you-start}

1. Installiere die drei Programme. Am einfachsten geht das mit dem Installer
   [Kraxn](kraxn.md): Hake MurmelCraft, KoflCraft und FoehnCraft an. Die
   anderen Wege stehen im [README](../README.md#install).
2. Lege einen Ordner an und hole die Eingabedateien. In einem Terminal (macOS,
   Linux oder Git Bash unter Windows):

   ```sh
   mkdir -p ~/t-junction && cd ~/t-junction
   base=https://raw.githubusercontent.com/chiefenne/Foehncraft/main/examples/quickstart
   for f in t_junction.stl patches_ready.json mesh_coarse.json mesh_fine.json t_junction.toml; do
     curl -fLO $base/$f
   done
   ```

   Ohne Terminal lädst du sie einzeln aus
   [examples/quickstart](https://github.com/chiefenne/Foehncraft/tree/main/examples/quickstart)
   herunter.

Die Geometrie ist eine Hälfte der Verzweigung, denn die andere Hälfte ist ihr
Spiegelbild. Das halbiert die Rechenzeit. Das Hauptrohr hat einen Durchmesser
von 50 mm, der Abzweig 28 mm. Die STL ist in Millimetern.

# Teil A: von Hand {#part-a-by-hand}

## 1. Die Öffnungen benennen {#1-name-the-openings}

Die STL ist nur eine Haut aus 9 008 Dreiecken. Der Löser muss wissen, wo das
Wasser eintritt, wo es austritt und was Wand ist. Du klickst jede Öffnung an
und gibst ihr einen Namen.

1. Starte MurmelCraft und wähle **File ▸ Import ▸ STL surface…**. Nimm
   `t_junction.stl`. Rechts öffnet sich das Panel **Prepare for meshing** beim
   Schritt **Patches**.
2. Klicke auf **Define patches**. Fahre mit dem Zeiger über die große ebene
   Fläche vorne. MurmelCraft umrandet das Dreieck unter dem Zeiger und nach
   einem Moment die ganze ebene Fläche, die ein Klick nimmt.

   ![Der Zeiger liegt auf der ebenen Fläche des halben Rohrs, und die ganze Fläche ist umrandet](images/quickstart/01-hover-the-plane.png)

3. Klicke. Ein kleines Fenster fragt nach dem Namen. Tippe `symmetry` und
   drücke Enter. Die Rolle wechselt von selbst auf Symmetry, weil der Name es
   sagt.

   ![Das Namensfenster mit dem Namen symmetry und der Rolle Symmetry](images/quickstart/02-name-the-patch.png)

4. Mach dasselbe für die drei Öffnungen. Nimm genau diese Namen, denn die
   Falldatei des Lösers verwendet sie auch:

   | Fläche | Name | Rolle |
   |---|---|---|
   | der Halbkreis am nahen Ende des langen Rohrs | `inlet_cold` | Inlet |
   | der Halbkreis oben auf dem Abzweig | `inlet_hot` | Inlet |
   | der Halbkreis am fernen Ende des langen Rohrs | `outlet` | Outlet |

   Das ferne Ende ist zuerst verdeckt. Klicke auf eine Ecke des Ansichtswürfels
   oben rechts, um das Modell zu drehen, bis du es siehst, oder ziehe mit der
   Maus.
5. Klicke neben der Überschrift Patches auf **Auto**. Alles, was noch keinen
   Namen hat, wird zu `walls`.

   ![Fünf Patches in fünf Farben: symmetry, inlet_cold, inlet_hot, outlet und walls](images/quickstart/03-five-patches.png)

6. Vergleiche die Liste mit dieser hier. Die Zahlen sind die Dreiecke jedes
   Patches:

   | symmetry | inlet_cold | inlet_hot | outlet | walls |
   |---|---|---|---|---|
   | 129 | 56 | 41 | 56 | 8 726 |

   Ein falscher Klick ist kein Problem: Ctrl + Z (Cmd + Z am Mac) nimmt ihn
   zurück, und ein Doppelklick auf einen Namen in der Liste ändert ihn.
7. Wähle **Prepare ▸ Save surface file as…** und speichere als
   `t_junction.vtkhdf` im selben Ordner. Diese Datei enthält die Dreiecke
   zusammen mit deinen Namen.

Mehr über das Benennen, auch für Öffnungen, die nicht eben sind:
[Randflächen eines Oberflächenmodells](patches.md).

## 2. Vernetzen und rechnen {#2-mesh-it-and-compute-it}

Zwei Befehle erledigen die Arbeit. Die Seiten der beiden Programme erklären sie
Zeile für Zeile; das ist die Kurzfassung:

```sh
cd ~/t-junction
kofl mesh t_junction.vtkhdf mesh_coarse --settings mesh_coarse.json
foehn flow t_junction.toml --out run_coarse
```

- Vernetzen: [Schnellstart von KoflCraft](https://github.com/chiefenne/KoflCraft/blob/main/docs/quickstart.md)
- Rechnen: [Schnellstart von FoehnCraft](https://github.com/chiefenne/Foehncraft/blob/main/docs/quickstart.md)

Sobald `run_coarse/fields.vtkhdf` da ist, kannst du gleich weitermachen.

## 3. Das Ergebnis ansehen {#3-look-at-the-result}

**Die Temperatur auf der Spiegelebene**

1. Wähle **File ▸ Open…** und nimm `run_coarse/fields.vtkhdf`. Die Namen aus
   Schritt 1 stehen links in der Liste unter Patches.
2. Drücke `2` für die schattierte Ansicht ohne Zellkanten.
3. Öffne die Liste **Colour by** in der Werkzeugleiste, scrolle zu den Feldern
   hinunter und wähle **temperature**.
4. Klicke auf die Seite **Right** des Ansichtswürfels. Du siehst jetzt gerade
   auf die Spiegelebene, also in die Mitte des Rohrs.

   ![Die Temperatur auf der Spiegelebene: Der heiße Strahl aus dem Abzweig biegt ins Rohr ein und mischt sich auf dem Weg zum Austritt](images/quickstart/04-temperature.png)

   Die Skala ist in Kelvin: 293 K sind 20 °C, 333 K sind 60 °C. Der heiße
   Strahl erreicht die gegenüberliegende Wand nicht. Das kalte Wasser drückt
   ihn zurück und trägt ihn in der Mitte des Rohrs weiter.

**Der Weg des heißen Wassers**

5. Klicke links unter RESULTS auf das **+** bei *Slices and surfaces* und wähle
   **Add streamlines ▸ From a patch ▸ inlet_hot**. Das Rohr wird durchsichtig,
   und Linien zeigen den Weg des Wassers.
6. Ein Rechtsklick auf die neue Zeile *Streamlines 1* ändert ihr Aussehen:
   **Shaded tubes**, und bei **Colour by** temperature. Klicke auf eine Ecke
   des Ansichtswürfels für eine perspektivische Ansicht.

   ![Röhren folgen dem heißen Wasser vom Abzweig ins Rohr](images/quickstart/05-streamlines.png)

**Eine Zahl an einem Punkt**

7. Blende die Stromlinien mit dem Auge vor ihrer Zeile aus und klicke wieder
   auf **Right** am Ansichtswürfel.
8. Drücke Shift + P und klicke zwei Rohrdurchmesser hinter dem Abzweig in die
   Mitte des Rohrs. Die Sonde zeigt dort die Temperatur, etwa 320 K (47 °C).
   Der Wert hängt ein wenig davon ab, wohin du klickst.

   ![Eine Sonde hinter dem Abzweig zeigt 320.5 K](images/quickstart/06-probe.png)

**Eine Prüfung des Netzes an der Wand**

9. Wähle **y_plus** in der Liste Colour by. Der Wert sagt, wie dick die erste
   Zelle an der Wand ist, gemessen im Maßstab der Turbulenz dort. Dieses Netz
   nutzt Wandfunktionen, die mit Werten von etwa 30 und mehr am besten
   arbeiten. Der Mittelwert ist hier 33. Niedriger ist er dort, wo das Wasser
   langsam ist, vor dem Abzweig.

   ![y+ an der Rohrwand: meist zwischen 20 und 45, höher dort, wo der Strahl das Wasser beschleunigt](images/quickstart/07-y-plus.png)

**Aufheben**

10. **File ▸ Export ▸ Export image…** schreibt ein Bild.
    **File ▸ Save session as…** behält die ganze Ansicht (Farben, Stromlinien,
    Sonde, Kamera), so kannst du morgen weitermachen.

## 4. Das feinere Netz {#4-the-finer-mesh}

Mach ein feineres Netz, rechne denselben Fall darauf und öffne auch dieses
Ergebnis:

```sh
kofl mesh t_junction.vtkhdf mesh_fine --settings mesh_fine.json
foehn flow t_junction.toml --set 'mesh.file="mesh_fine/foehncraft.vtkhdf"' --out run_fine
```

Zusammen dauert das etwa 3 Minuten. Öffne dann `run_fine/fields.vtkhdf`, färbe
es nach der Temperatur ein und drücke `1` für die Zellkanten. Vergleiche es mit
dem groben Ergebnis:

![Die Temperatur hinter dem Abzweig auf beiden Netzen mit eingezeichneten Zellen](images/quickstart/coarse-and-finer.jpg)

Der Strahl liegt an derselben Stelle, aber die Schicht zwischen heißem und
kaltem Wasser ist auf dem feineren Netz dünner. Das grobe Netz verschmiert sie.
Die [Seite von FoehnCraft](https://github.com/chiefenne/Foehncraft/blob/main/docs/quickstart.md#5-the-finer-mesh)
vergleicht die Zahlen und sagt, wie du herausfindest, ob ein Netz fein genug
ist.

Was MurmelCraft sonst noch von einem Ergebnis zeigen kann (Schnitte,
Isoflächen, Pfeile, Filme), steht in der
[Anleitung zur Auswertung](post-processing.md).

# Teil B: mit einem KI-Assistenten {#part-b-with-an-ai-assistant}

Ein KI-Assistent kann dieselben Schritte für dich machen. Du schreibst in
einfachen Worten, was du willst, der Assistent ruft die Werkzeuge von
MurmelCraft auf, und du prüfst, was er getan hat. Er benutzt dieselben
Werkzeuge wie die Knöpfe des Fensters.

## 1. Einmal verbinden {#1-connect-it-once}

Du brauchst einen Assistenten, der auf deinem Rechner Programme starten kann.
Das ist der Eintrag für Claude Code; andere Assistenten stehen in
[agents.md](agents.md).

```sh
claude mcp add --scope user murmelcraft-live -- /full/path/to/murmel mcp --live --root ~/t-junction
claude mcp list
```

`murmel` liegt neben `murmelcraft` im Installationsordner. Der Assistent darf
nur in `~/t-junction` lesen und schreiben. Mit `--live` arbeitet er in deinem
offenen Fenster, du siehst also jeden Schritt, und **Stop** in der Statusleiste
beendet ihn (macOS und Linux). Unter Windows lässt du `--live` weg; der
Assistent arbeitet dann ohne Fenster und zeigt dir Bilder.

## 2. Die Öffnungen benennen {#2-name-the-openings}

Starte MurmelCraft, starte den Assistenten in `~/t-junction` und schreibe:

> *„Öffne t_junction.stl. Das ist die Hälfte einer T-Verzweigung mit einer
> Spiegelebene bei x = 0. Benenne die Patches: inlet_cold ist das Rohrende beim
> kleinsten y, outlet das Ende beim größten y, inlet_hot das obere Ende des
> Abzweigs, symmetry die Spiegelebene, alles Übrige walls. Zeig mir ein Bild
> und speichere es als t_junction.vtkhdf.“*

Diese Aufrufe stammen aus dem Chat, der auf Englisch geführt wurde. Sie sind in
[tools/agent/chats/quickstart](../tools/agent/chats/quickstart) aufgezeichnet
(`patches.json`, die Antworten liegen daneben):

| # | Aufruf | Was zurückkam |
|---|---|---|
| 1 | `mesh.open` | 9 008 Dreiecke, von (−25, −150, −25) bis (0, 450, 130) mm |
| 2 | `patch.select_plane` bei (−10, −150, 0) | `inlet_cold`, 56 Dreiecke, 981 mm² |
| 3 | `patch.select_plane` bei (−6, 0, 130) | `inlet_hot`, 41 Dreiecke, 308 mm² |
| 4 | `patch.select_plane` bei (−10, 450, 0) | `outlet`, 56 Dreiecke, 981 mm² |
| 5 | `patch.select_plane` bei (0, 100, 0) | `symmetry`, 129 Dreiecke |
| 6 | `patch.rest` | `walls`, 8 726 Dreiecke |
| 7 | `patch.list` | jedes Dreieck liegt in genau einem Patch |
| 8 bis 10 | `display.color_by`, `view.standard`, `export.image` | das Bild unten |
| 11 | `patch.save` | `t_junction.vtkhdf` |

![Die fünf Patches im Bild des Assistenten](images/quickstart/chat-patches.jpg)

**Prüfe es selbst.** Zwei Halbkreise müssen dieselbe Fläche haben (das Rohr hat
an beiden Enden denselben Durchmesser), und das Bild muss die Namen dort
zeigen, wo du sie erwartest.

## 3. Das Ergebnis ansehen {#3-look-at-the-result_1}

Nach dem Vernetzen und Rechnen (auch das kann der Assistent, siehe den KI-Teil
der Seiten von [KoflCraft](https://github.com/chiefenne/KoflCraft/blob/main/docs/quickstart.md)
und [FoehnCraft](https://github.com/chiefenne/Foehncraft/blob/main/docs/quickstart.md))
schreibst du:

> *„Öffne run_coarse/fields.vtkhdf. Zeig mir den Weg des heißen Wassers,
> eingefärbt nach der Temperatur. Ist das Wasser am Austritt gut gemischt?“*

Die Aufrufe (`mixing.json` im selben Ordner):

| # | Aufruf | Was zurückkam |
|---|---|---|
| 1, 2 | `mesh.open`, `field.list` | 26 434 Zellen; Temperatur von 293.1 bis 333.2 K |
| 3, 4 | `display.render_mode`, `display.color_by` | schattiert, eingefärbt nach der Temperatur |
| 5 | `stream.set` ab `inlet_hot`, 40 Startpunkte, Röhren | die Stromlinien |
| 6, 7 | `view.standard`, `export.image` | das Bild ganz oben auf dieser Seite |
| 8 | `stream.clear` | |
| 9 | `probe.at` 3 mm unter der oberen Wand am Austritt | 305.4 K |
| 10 | `probe.at` 3 mm über der unteren Wand am Austritt | 303.0 K |

Eine gute Antwort aus diesen Zahlen: *„Noch nicht. Vollständig gemischtes
Wasser hätte überall 306.5 K. Am Austritt hat das Wasser oben 305.4 K und unten
303.0 K, die Mitte muss also wärmer sein als der Mittelwert. Das Bild zeigt es:
Der grüne Kern ist der Rest des heißen Strahls.“*

**Prüfe es selbst.** Frag den Assistenten nach den Punkten, an denen er eine
Zahl abgelesen hat, und setze dort im Fenster eine Sonde.

# Wenn etwas schiefgeht {#if-something-goes-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| `command not found: kofl`, `foehn` oder `murmel` | Das Programm ist installiert, aber das Terminal kennt seinen Ordner nicht. Öffne zuerst ein neues Terminal. Hilft das nicht, nimm den vollen Pfad des Programms, zum Beispiel `/Applications/MurmelCraft.app/Contents/MacOS/murmel`. Siehe [install.md](install.md). |
| Das Fenster öffnet sich nicht oder schließt sich sofort | MurmelCraft braucht einen Grafiktreiber: Metal unter macOS, Vulkan unter Linux, DirectX 12 unter Windows. Unter Linux muss `vulkaninfo --summary` deine Grafikkarte anzeigen; ohne eine installierst du `mesa-vulkan-drivers`, das auf der CPU zeichnet. Über einen Remotedesktop fehlt der Treiber oft. |
| macOS oder Windows warnt vor einem unbekannten Programm | [install.md](install.md#a-downloaded-release) zeigt den Knopf, der es erlaubt. |
| `curl: (22) … 404` | In der Adresse ist ein Tippfehler. Öffne den [Ordner](https://github.com/chiefenne/Foehncraft/tree/main/examples/quickstart) im Browser und lade die Dateien dort herunter. |
| Die STL öffnet sich, aber rechts ist kein Panel | **Prepare ▸ Define patches** öffnet es. |
| Ein Klick nimmt nur einen Teil einer Fläche oder nichts | Das Werkzeug **Flat** muss an sein. Der Zeiger muss auf der Fläche selbst liegen, nicht auf ihrer Kante. |
| `t_junction.vtkhdf` ist nicht im Ordner | Der Dateidialog beginnt im zuletzt benutzten Ordner. Speichere noch einmal und achte im Dialog auf den Ordner. |
| Der Vernetzer hält an mit `PATCH001` … has no role | Ein Patch hat noch die Rolle Unspecified. Wähle die Rolle in der Liste oder klicke auf **Auto** und speichere noch einmal. |
| Der Löser hält an mit `BC001` oder `BC002` | Ein Name weicht von der Tabelle in Schritt 1 ab. Doppelklicke ihn in der Liste, berichtige ihn, speichere und vernetze neu. |
| Das Ergebnis öffnet sich ohne Farben | Colour by steht noch auf Patch. Wähle ein Feld; die Liste muss gescrollt werden. |
| Das Fenster ist langsam | Das grobe Ergebnis hat 26 434 Zellen und ist für einen normalen Rechner kein Problem. Zeigt die Statusleiste `llvmpipe`, zeichnet die CPU: Installiere den Treiber der Grafikkarte. |
| Der Assistent listet die Werkzeuge nicht auf | Der Pfad von `murmel` im Eintrag ist falsch, oder der Ordner nach `--root` existiert nicht. [agents.md](agents.md) hat eine Liste der Ursachen. |

Ist es etwas anderes? Eröffne ein
[Issue](https://github.com/chiefenne/MurmelCraft/issues) mit der Meldung, dem
Schritt und deinem System.
