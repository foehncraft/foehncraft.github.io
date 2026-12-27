---
source_sha256: b2a5ffd33e7fbd29543e81212a6d4f1a622fec09d84dd1950c5838b1bd354f08
---
# Kraxn, der Installer {#kraxn-the-installer}

Kraxn installiert MurmelCraft, KoflCraft und FoehnCraft unter macOS, Linux
und Windows, für dich allein oder für alle Benutzer des Rechners, aus den
GitHub-Releases oder aus einem Ordner heruntergeladener Dateien, mit
mehreren Versionen nebeneinander. *Kraxn* ist tirolerisch für das
Tragegestell auf dem Rücken: Es trägt die drei den Berg hinauf.

![Kraxn 0.2.0, der Startbildschirm „Install the family" im dunklen Design](images/kraxn-installer-home.png)

*Kraxn 0.2.0 unter macOS, dunkles Design: Der Startbildschirm listet die drei Programme mit Schaltflächen zum Installieren oder Aktualisieren und zum Verwalten des Installierten.*

> **Kraxn herunterladen, neuestes Release:** [macOS](https://github.com/chiefenne/MurmelCraft/releases/latest/download/kraxn-macos-universal.dmg) · [Windows](https://github.com/chiefenne/MurmelCraft/releases/latest/download/kraxn-windows-x86_64.exe) · [Linux x86-64](https://github.com/chiefenne/MurmelCraft/releases/latest/download/kraxn-linux-x86_64.tar.gz) · [Linux ARM](https://github.com/chiefenne/MurmelCraft/releases/latest/download/kraxn-linux-aarch64.tar.gz)  
> macOS 11 oder neuer (Apple Silicon und Intel), Windows 10 oder 11, Linux mit glibc 2.28 oder neuer. Alle Dateien und Prüfsummen: [Releases](https://github.com/chiefenne/MurmelCraft/releases/latest).

Diese Seite beschreibt den Kern, das Fenster, den Textmodus, Builds aus dem
Quelltext, Menüeinträge und Dateitypen. Python und Gmsh, ffmpeg, Beispiele
und die Einrichtung der KI-Assistenten folgen in den nächsten Pull Requests.

## Starten {#start-it}

Jedes Release von MurmelCraft, KoflCraft und FoehnCraft enthält Kraxn, eine
Datei je System, ohne Version im Namen, damit die Download-Links immer auf
das neueste Release zeigen (`kraxn --version` und die Release-Notizen nennen
die Version): `Kraxn.app` in `kraxn-macos-universal.dmg`,
`kraxn-windows-x86_64.exe` und `kraxn` in
`kraxn-linux-x86_64.tar.gz` oder `kraxn-linux-aarch64.tar.gz`. Es braucht
sonst nichts auf dem Rechner: kein Rust, kein Python, keinen Paketmanager
(Downloads, SHA-256-Prüfungen und das Entpacken sind eingebaut; unter
Windows ist die C-Laufzeit eingebunden). Ab v0.9.2 ist
die Mac-App mit einer Apple Developer ID signiert und von Apple notarisiert,
sie öffnet sich also mit einem normalen Doppelklick. Kraxn 0.2.0 aus v0.9.1
und ältere sind nicht signiert: macOS fragt vor dem ersten Start einmal nach
(erste Möglichkeit: Systemeinstellungen ▸ Datenschutz & Sicherheit ▸
Sicherheit ▸ **Dennoch öffnen**, wie Apple es in
[Mac-App eines unbekannten Entwicklers öffnen](https://support.apple.com/guide/mac-help/mh40616/mac)
beschreibt; zweite Möglichkeit:
`xattr -dr com.apple.quarantine /Applications/Kraxn.app` im Terminal).
Unter Windows ist Kraxn nicht signiert: SmartScreen lässt es unter
**Weitere Informationen** ▸ **Trotzdem ausführen** durch. Die
Programme, die Kraxn installiert, lädt Kraxn selbst herunter, nicht ein
Browser, deshalb fragt macOS dafür nicht erneut.

Unter Windows startet ein Doppelklick nur das Fenster (Kraxn trennt sich
von dem Konsolenfenster, das Windows dafür öffnet); aus einem Terminal
gestartet, behält Kraxn es für den Textmodus. Wenn sich das Fenster nicht
öffnen lässt (kein Grafiktreiber, eine Remote-Sitzung ohne Desktop) und
Kraxn aus einem Terminal gestartet wurde, stellt es dieselben Fragen dort.

Aus dem Quelltext:

```sh
cargo run --release -p kraxn            # das Fenster (ohne Desktop der Textmodus)
cargo run --release -p kraxn -- text    # die Fragen in diesem Terminal
cargo run --release -p kraxn -- apply plan.toml
cargo run --release -p kraxn -- call installed.list --input '{"scope": "user"}'
```

Das Fenster geht dieselben Fragen durch wie der Textmodus, eine Seite je
Frage: für dich oder für alle Benutzer (und der Ordner), die
GitHub-Releases oder ein Ordner mit Downloads, welche Programme und
Versionen (ein Programm ohne Datei für diesen Rechner sagt das), der PATH,
dann jeder Schritt, wobei die mit Administratorrechten markiert sind.
„Install" führt sie in einem Thread aus und zeigt das Ergebnis jedes
Schritts, die SHA-256-Prüfung und den Startcheck. „Save as plan file"
schreibt die Antworten für `kraxn apply`. „Manage what is installed" listet
die Versionen für dich oder für alle Benutzer auf, macht eine zur
Standardversion und entfernt eine Version oder alle eines Programms. Das
Fenster öffnet sich auf den drei Programmen, jedes mit seinem Logo und dem,
was es tut; eine Seitenleiste zeigt das Logo von Kraxn und die Schritte der
Installation (erledigte sind abgehakt), auf den anderen Seiten die
Programme. Auswahlmöglichkeiten sind Karten, die Hauptschaltfläche einer
Seite ist in der Akzentfarbe, und das Fenster und sein Symbol tragen das
Logo von Kraxn. Das Fenster folgt dem dunklen oder hellen Design des
Systems (die Sonne-und-Mond-Schaltfläche schaltet um) und verwendet die
Design-Tokens von MurmelCraft; jedes Bedienelement hat einen Namen für
Screenreader.

Der Textmodus fragt: was zu tun ist (installieren, die Standardversion
ändern, entfernen, auflisten), für wen, woher, welche Programme und
Versionen und ob sie in den PATH kommen sollen. Dann zeigt er jeden
Schritt, markiert die, die Administratorrechte brauchen, bietet an, die
Antworten als Plan-Datei zu speichern, und führt bei einem Ja aus. Nach der
Installation startet er den Check jedes Produkts (`murmel help`,
`kofl commands`, `foehn info`) und sagt, was zurückkam.

## Für wen, und wohin {#for-whom-and-where}

| System | Für dich | Für alle Benutzer |
|---|---|---|
| macOS | `~/.local/opt/<Title>/<version>`, Links in `~/.local/bin` | `/opt/<Title>/<version>`, Links in `/usr/local/bin` |
| Linux | `~/.local/opt/<Title>/<version>`, Links in `~/.local/bin` | `/opt/foehncraft/<Title>/<version>`, Links in `/usr/local/bin` |
| Windows | `%LOCALAPPDATA%\Programs\Kraxn\<Title>\<version>`, Links in `...\Kraxn\bin` | `%ProgramFiles%\Kraxn\<Title>\<version>`, Links in `...\Kraxn\bin` |

`<Title>` ist `MurmelCraft`, `KoflCraft` oder `Foehncraft`. Ein anderer
Stamm (`prefix` in einem Plan, oder die Ordnerfrage) legt alles darunter
ab, mit den Links in `<prefix>/bin`. Unter Linux ist der Systemordner der
gemeinsame Ordner `/opt/foehncraft`, derselbe, den `tools/install-shared.sh`
verwendet; frühere Installationen unter `/opt/<Title>` werden weiterhin
gefunden, aufgelistet, aktualisiert und entfernt.

## Wer die Installation lesen darf (macOS und Linux) {#who-may-read-the-install-macos-and-linux}

Kraxn setzt die Rechte selbst, deine `umask` (etwa 0007) entscheidet also
nie darüber, und die von root auch nicht. Standardmäßig darf jeder Benutzer
lesen und ausführen: Ordner und Programme 755, Dateien 644, bei einer
Systeminstallation auch `/opt/foehncraft` und die Produktordner.

| Auswahl (Fenster, Textmodus) | Plan | Rechte |
|---|---|---|
| Every user (alle Benutzer) | `permissions = "everyone"` (Standard) | 755 / 644 |
| One group (eine Gruppe) | `permissions = "group"`, `group = "cfd"` | 750 / 640, Eigentümer ist die Gruppe |
| My own modes (eigene Rechte) | `permissions = "custom"`, `dir_mode = "0750"`, `file_mode = "0640"` | deine (oktal) |

`dir_mode` und `file_mode` ändern auch die Rechte der Gruppenauswahl, und
`group` passt zu `custom`. Programme bekommen die Ausführungsrechte, die zu
den Leserechten von `file_mode` passen. Kraxn lehnt Rechte ab, mit denen
jeder Benutzer schreiben könnte (`o+w`), Rechte, die dich aussperren (Ordner
unter 0700, Dateien unter 0600), und eine Gruppe, die es nicht gibt
(`KRX010`, `KRX008`). Unter Windows bleiben die Zugriffsregeln der Ordner;
die Einstellung wird dort nicht angeboten.

Jeder Versionsordner enthält `bin/` mit den Programmen, `README.md`,
`LICENSE` und `kraxn.toml` (was Kraxn installiert hat: die Release-Datei,
ihre SHA-256 und ob `SHA256SUMS.txt` sie bestätigt hat). Unter macOS und
Linux enthält er außerdem `env.sh` und `env.csh`; der Produktordner enthält
`current` (die Standardversion), `use.sh` (`<name>-use VERSION` schaltet
eine Shell um) und Modul-Dateien für Environment Modules und Lmod: die
Dateien von `tools/install-shared.sh`, sodass Kraxn und dieses Skript die
Versionen des anderen sehen. Unter Windows steht die Standardversion in
`default.txt`, und die Links sind harte Links (keine Administratorrechte
oder Entwicklermodus nötig).

Die Links im PATH zeigen über `current`, eine neue Standardversion braucht
also keine neuen Links. Kraxn setzt den PATH-Ordner in den PATH neuer
Terminals, wenn er noch nicht darin ist: ein markierter Block in
`~/.profile` (und `~/.bashrc`, `~/.zshrc`, falls vorhanden) unter Linux, in
`~/.zprofile` (und `~/.bash_profile`) unter macOS, der `Path` des Benutzers
oder des Rechners unter Windows. Das Entfernen des letzten Produkts nimmt
den Block wieder weg.

## Menüeintrag und Dateitypen {#menu-entry-and-file-types}

MurmelCraft, das Programm mit Fenster, bekommt einen Menüeintrag
(`menu = true`, der Standard) und öffnet seine Dateien
(`file_types = true`): standardmäßig `.murmel`-Sitzungen, `.vtu` und
`.vtkhdf` unter „Öffnen mit", sodass ein Programm, das diese schon öffnet
(ParaView), sie behält. Ratsch, das Chatfenster im MurmelCraft-Release ab
0.12.0, bekommt auf dieselbe Weise einen eigenen Menüeintrag
(`io.github.chiefenne.ratsch.desktop`, `Ratsch.app`, `Ratsch.lnk`, startet
`current/bin/ratsch`), ohne Dateitypen; ein älteres MurmelCraft ohne
`ratsch` bekommt keinen. Der Katalog nennt solche Programme unter
`[[product.apps]]`.

| System | Menüeintrag | Dateitypen |
|---|---|---|
| Linux | `io.github.chiefenne.murmelcraft.desktop` und sein Symbol in `~/.local/share` (alle Benutzer: `/usr/local/share`), startet `current/bin/murmelcraft` | eine shared-mime-info-Datei, `update-mime-database`, `xdg-mime default` für `.murmel` |
| macOS | `MurmelCraft.app` in `~/Applications` (alle Benutzer: `/Applications`), dessen Programm `current/bin/murmelcraft` ist | noch nicht: macOS reicht eine doppelt angeklickte Datei per Apple Event an die App weiter, was MurmelCraft noch nicht liest |
| Windows | `MurmelCraft.lnk` im Startmenü (das des Benutzers oder das aller), das das Programm der Standardversion nennt; eine neue Standardversion schreibt es neu | `HKCU\Software\Classes` (alle Benutzer: `HKLM`): `MurmelCraft.murmel` als Standard von `.murmel`, `OpenWithProgids` für `.vtu` und `.vtkhdf` |

Das Entfernen von MurmelCraft entfernt sie wieder, auch die von Ratsch
(unter macOS nur eine App, die Kraxn geschrieben hat).

## Python, ffmpeg und Beispiele {#python-ffmpeg-and-examples}

**Python für FoehnCraft** (`python = "venv"`, der Standard): ein venv im
Versionsordner (`<version>/venv`) mit Gmsh, NumPy, Matplotlib und h5py von
PyPI, dasselbe wie `tools/install-shared.sh --python venv`. `env.sh`,
`env.csh` und die Modul-Datei setzen `venv/bin` in den PATH, sodass die
Beispielskripte nach `source …/current/env.sh` `python` und `gmsh` finden.
Fehlt Python 3 oder sein venv-Modul, installiert Kraxn es zuerst (apt oder
dnf, Homebrew, winget); unter Linux installiert es auch die Bibliotheken,
die das pip-Gmsh lädt (libGLU und vier X11- und OpenMP-Bibliotheken) und
fragt nur für diesen Schritt nach Administratorrechten. Am Ende führt es
`import gmsh, numpy, matplotlib, h5py` aus und startet Gmsh einmal im venv.
`python = "system"` nimmt stattdessen die Pakete der Distribution
(`python3-gmsh` und die übrigen, mit apt oder dnf, ohne pip);
`python = "none"` lässt Python weg. Ohne Internet nimmt pip die Pakete aus
einem Ordner `wheels` im Ordner der Downloads (erzeuge ihn mit
`pip download -d wheels gmsh numpy matplotlib h5py` auf einem Rechner
desselben Systems); ohne ihn installiert Kraxn die Programme und sagt, dass
das venv ausgelassen wurde.

**ffmpeg für MurmelCraft** (`ffmpeg = true`, der Standard): MurmelCraft
schreibt MP4-Filme mit dem ffmpeg des Systems. Fehlt es, installiert Kraxn
es (apt `ffmpeg`, dnf `ffmpeg-free`, Homebrew, winget `Gyan.FFmpeg`).
Geht das nicht oder funktioniert es nicht, läuft die Installation weiter und
sagt es; GIF-Filme brauchen nichts.

**Beispiele** (`examples = true`, der Standard): der Ordner `examples` von
KoflCraft und FoehnCraft aus dem Quelltext des Releases (GitHubs Archiv des
Tags oder das des Baus aus dem Quelltext), kopiert nach
`<version>/examples`. Ohne Internet lege „Source code (tar.gz)" der
Release-Seite (`KoflCraft-0.3.1.tar.gz`, `Foehncraft-1.3.0.tar.gz`) in den
Ordner der Downloads; ohne sie sagt Kraxn, dass die Beispiele ausgelassen
wurden.

Das venv und die Beispiele liegen im Versionsordner, das Entfernen der
Version entfernt sie also mit.

## KI-Assistenten {#ai-assistants}

Kraxn findet die KI-Assistenten auf diesem Rechner, die einen lokalen
MCP-Server starten können: Claude Code (sein Programm `claude`), Claude
Desktop (macOS und Windows), ChatGPTs Codex (`~/.codex`, gemeinsam vom
Befehl `codex`, der ChatGPT-Desktop-App und der IDE-Erweiterung genutzt)
und Gemini CLI (`~/.gemini`). Das Fenster hakt die gefundenen an; der
Textmodus fragt bei jedem; ein Plan nennt sie
(`assistants = ["claude-code", "codex"]`). Der Server jedes installierten
Programms wird unter dem Namen eingetragen, den sein README verwendet:

| Programm | Name | Befehl |
|---|---|---|
| MurmelCraft | `murmelcraft-live` (Windows: `murmelcraft`) | `murmel mcp --live --root ~/murmel-work` (Windows: ohne `--live`) |
| KoflCraft | `koflcraft` | `kofl mcp --read-root ~/kofl-work --write-root ~/kofl-work` |
| FoehnCraft | `foehn` | `foehn mcp --read-root ~/foehn-work --write-root ~/foehn-work` |

Der Befehl ist das Programm der Standardversion (über `current`, unter
Windows über den Link im PATH-Ordner), eine neue Standardversion braucht
also keine neue Registrierung; `assistant_dir` nennt einen Ordner für alle
drei statt der Ordner `~/…-work`, die Kraxn anlegt. Claude Code wird mit
seinem eigenen `claude mcp remove` und `claude mcp add --scope user`
geändert; die `claude_desktop_config.json` von Claude Desktop, die
`settings.json` von Gemini (ihre `mcpServers`) und die `config.toml` von
Codex (`[mcp_servers.NAME]`) werden direkt bearbeitet, der Rest jeder Datei
bleibt erhalten (JSON-Schlüssel kommen sortiert zurück). Vor jeder Änderung
kopiert Kraxn die Datei nach `<Datei>.kraxn-backup`. Am Ende startet es
jeden Server einmal und fragt ihn mit dem `initialize` von MCP; die Antwort
ist Teil des Ergebnisses. Claude Desktop liest seine Einstellungen beim
Start, starte es also neu. Das Entfernen eines Programms nimmt seinen
Server wieder aus den Assistenten, aber nur einen Eintrag, der in diese
Installation zeigt.

## Administratorrechte {#administrator-rights}

Kraxn läuft als du. Nur die Schritte, die in Systemordner schreiben, laufen
mit Administratorrechten: Kraxn schreibt sie in eine Datei in einem Ordner,
den nur du lesen kannst, und startet `kraxn admin-run` mit der eigenen
Abfrage des Systems (`sudo` in einem Terminal, `pkexec` auf einem
Linux-Desktop, der Passwortdialog von macOS, Windows UAC). Downloads,
Prüfungen und das Entpacken laufen nie mit erhöhten Rechten.

Unter Linux bleibt das Fenster deines, auch bei der Systeminstallation: Nur
`kraxn admin-run` läuft als root, gestartet über `/bin/sh` mit umask 022
(pkexec und sudo geben die umask des Benutzers weiter, was mit 0007 Ordner
ergab, die sonst niemand betreten konnte, und eine Ergebnisdatei, die das
Fenster nicht lesen konnte). Wenn sich kein Passwortfenster öffnen lässt
(kein polkit-Agent in der Sitzung, oder Wayland ohne einen) oder die Anfrage
abgelehnt wird, sagt das Fenster, was davon zutrifft, und nennt den Ausweg:
`sudo /path/to/kraxn text` in einem Terminal. Das ganze Fenster als root zu
starten (`pkexec kraxn`, `xhost +`, `ssh -X root@`) ist nicht nötig, und der
Desktop von Debian erlaubt es nicht.

## Prüfungen {#checks}

Jede Datei wird gegen die `SHA256SUMS.txt` des Releases geprüft, bevor
etwas kopiert wird. Eine Datei, die nicht passt, stoppt die Installation
(`KRX004`); eine Datei, die keine `SHA256SUMS.txt` aufführt, stoppt sie
auch (`KRX005`), außer der Plan sagt `require_checksums = false`; dann
steht im Bericht „not checked". Archive dürfen nur einfache Dateien unter
ihrem einen obersten Ordner enthalten; ein Link oder ein Pfad außerhalb
wird abgelehnt (`KRX006`).

## Aus dem Quelltext bauen {#build-from-the-source}

Hat ein Release keine Datei für deinen Rechner (ein älteres Linux, ein
System, das die Releases noch nicht abdecken), oder willst du das
MPI- oder GPU-Backend von FoehnCraft, baut Kraxn das Release aus seinem
Quelltext: Wähle im Fenster für ein Programm „Build from the source",
antworte im Textmodus mit `s` oder schreibe `from = "source"` in einen
Plan.

Kraxn prüft zuerst die Werkzeuge, die der Bau braucht, und listet sie auf
der Schritte-Seite auf:

| Werkzeug | Gebraucht von | Fehlt es, … |
|---|---|---|
| Rust (mindestens das `min_rust` des Produkts) | alle drei | aktualisiert Kraxn es mit `rustup` oder lädt `rustup-init` herunter (geprüft gegen seine `.sha256`) und installiert Rust in dein `~/.cargo` |
| C-Compiler und Linker (und C++ für FoehnCraft) | alle drei | Linux: `apt-get install build-essential` oder `dnf install gcc gcc-c++ make` (Administrator); Windows: die Visual Studio C++ Build Tools mit `winget`; macOS: startet Apples Installer der Command Line Tools (`xcode-select --install`, er fragt in einem eigenen Fenster) und wartet bis zu eine Stunde, bis `xcode-select -p` sie findet |
| CMake 3.10 oder neuer | FoehnCraft (HDF5 und METIS) | `apt`/`dnf`, `brew install cmake`, `winget install Kitware.CMake`; ohne diese (ein Mac ohne Homebrew, Windows ohne winget, ein anderes Linux) Kitwares eigenes CMake 3.31.6 aus dessen GitHub-Release, geprüft gegen die `SHA-256.txt` des Releases, in den Werkzeugordner von Kraxn (`~/.local/share/kraxn/tools/cmake`, Windows `%LOCALAPPDATA%\Kraxn\tools\cmake`), als du |
| Open MPI und libclang | FoehnCraft mit `mpi` | `apt`/`dnf` (`libopenmpi-dev openmpi-bin libclang-dev` oder `openmpi-devel clang-devel`), `brew install open-mpi`; nicht unter Windows |

Die Schritte, die Werkzeuge installieren, werden vor dem Ausführen
gezeigt wie jeder andere Schritt; ein Werkzeug, das nur du installieren
kannst (ein C-Compiler auf einem Linux ohne `apt` oder `dnf`, Open MPI auf
einem Mac ohne Homebrew), stoppt den Plan mit `KRX015` und einem Hinweis,
was zu tun ist, und „Check again" schaut noch einmal nach. Kraxn durchsucht
auch seinen eigenen Werkzeugordner, und der PATH des Baus enthält ihn.
Dann lädt Kraxn GitHubs Archiv des Tags des Releases herunter, führt für
jedes Programm des Produkts `cargo install --locked` aus (mit `--features`
und `-C target-cpu=native`, wenn du einen auf diesen Rechner abgestimmten
Bau verlangst), zeigt die Ausgabe von cargo, während sie kommt, und legt
die Programme wie die eines Releases ab. Der Bau läuft als du; nur das
Kopieren in Systemordner fragt nach Administratorrechten. Die Quittung
(`kraxn.toml`) sagt `source = "build"` mit dem Tag, den Features und
`rustc --version`. Ein Bau braucht das Internet (cargo lädt die Crates
herunter), er lässt sich also nicht mit einem Ordner mit Downloads
kombinieren. Der Build-Ordner (für FoehnCraft mehrere GB) liegt im
temporären Arbeitsordner von Kraxn und wird entfernt, wenn Kraxn endet.

## Die Build-Umgebung {#the-build-environment}

Um MurmelCraft, KoflCraft und FoehnCraft selbst aus dem Quelltext zu bauen
(ein Klon des Repositorys, deine eigenen Änderungen), hake auf der
Programmseite „Set up the build environment" an (mit oder ohne Programm),
wähle im Textmodus seine Nummer oder schreibe `build_env = true` in einen
Plan. Kraxn prüft und installiert dann für dich, was der Bau aller drei
braucht: Rust (das höchste `min_rust` der drei), einen C- und
C++-Compiler samt Linker und CMake, wie in der Tabelle oben; „Also Open MPI
and libclang" (`build_env_mpi = true`, nicht unter Windows) fügt das
`mpi`-Feature von FoehnCraft hinzu.

Die Werkzeuge bleiben in deinem PATH: rustup läuft ohne
`--no-modify-path`, trägt also `~/.cargo/bin` in die Startdateien deiner
Shell ein (unter Windows in den Path des Benutzers); ein CMake, das Kraxn
von Kitware geholt hat, wird nach `~/.local/bin` verlinkt (`cmake`,
`ctest`, `cpack`), das Kraxn wie bei den Programmen in den PATH neuer
Terminals setzt, und unter Windows kommt sein Ordner `bin` in den Path des
Benutzers. Öffne danach ein neues Terminal. Ein Rust, das schon in
`~/.cargo/bin` liegt, aber nicht im PATH ist (ein früherer Bau aus dem
Quelltext durch Kraxn), bekommt einen Hinweis: `source ~/.cargo/env`. Die
Build-Umgebung braucht das Internet.

## Ohne Internet {#without-internet}

Lege die Release-Archive deines Systems und ihre `SHA256SUMS.txt` in einen
Ordner (oder je einen Ordner je Produkt oder Release, jeweils mit eigener
`SHA256SUMS.txt`) und wähle „A folder of downloaded release files" oder
setze `offline_dir` im Plan. Online verwendet Kraxn die Zertifikate des
Systems (Firmen-Proxys mit eigenem Stammzertifikat funktionieren) und den
Proxy aus `HTTPS_PROXY` oder `ALL_PROXY`; `GITHUB_TOKEN` hebt das Limit von
GitHub von 60 Anfragen pro Stunde auf.

## Plan-Dateien {#plan-files}

```toml
format = "kraxn.plan"
format_version = "1.0"
scope = "system"            # user (Standard) oder system
# prefix = "/apps"          # ein anderer Installationsstamm
# offline_dir = "/srv/kraxn"
# permissions = "group"     # everyone (Standard), group oder custom (macOS, Linux)
# group = "cfd"             # mit group
# dir_mode = "0750"         # oktal; mit custom, oder um eine Vorgabe zu ändern
# file_mode = "0640"
path = true                 # die Programme in den PATH setzen (Standard)
menu = true                 # Menüeintrag von MurmelCraft (Standard)
file_types = true           # .murmel, .vtu, .vtkhdf öffnen in MurmelCraft (Standard)
python = "venv"             # Python für FoehnCraft: venv (Standard), system oder none
ffmpeg = true               # ffmpeg für die MP4-Filme von MurmelCraft, falls es fehlt (Standard)
examples = true             # die Beispiele von KoflCraft und FoehnCraft (Standard)
assistants = ["claude-code"]  # die MCP-Server eintragen: claude-code,
                            # claude-desktop, codex, gemini (Standard: keine)
# assistant_dir = "/home/me/cfd"  # ihr Ordner (Standard: ~/<Programm>-work)
# build_env = true          # Rust, C/C++-Compiler, CMake für eigene Builds
#                           # (ein Plan darf dann kein [[install]] haben)
# build_env_mpi = true      # mit build_env: auch Open MPI und libclang
require_checksums = true    # Standard

[[install]]
product = "foehncraft"
version = "1.3.0"           # Standard: die neueste
make_default = true         # Standard
# replace = true            # dieselbe Version erneut installieren
# from = "source"           # hier bauen statt die Release-Datei zu nehmen
# features = ["mpi"]        # mit from = "source": mpi, cuda
# native = true             # mit from = "source": nur für diese CPU

[[install]]
product = "koflcraft"
```

`kraxn apply plan.toml` zeigt die Schritte und fragt; `--yes` führt ohne
die Frage aus (für Skripte), `--dry-run` zeigt sie nur. Ein unbekanntes
Feld stoppt den Plan, sodass ein Tippfehler nie still eine Installation
ändert.

## Werkzeuge {#tools}

Jede Aktion ist ein Werkzeug der Registry, JSON hinein und heraus, gleich
für den Textmodus, das Fenster und `kraxn call`:
[kraxn-tools.md](kraxn-tools.md).
