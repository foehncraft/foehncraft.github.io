---
source_sha256: d93a5a7cd2538ca0268f81e348a8e38ad8fcdd21e8abea953c3cc599a73f76b2
---
# Installieren und aktualisieren {#install-and-update}

Jedes Release seit 1.2.0 enthält fertige Programme für Linux, macOS und
Windows mit `SHA256SUMS.txt` (README, „Download a release"; am schnellsten geht es mit dem Installer Kraxn,
[Schnellinstallation mit Kraxn](../README.md#quick-install-with-kraxn)); der Bau aus dem
Quelltext, wie auf dieser Seite, liefert das neueste `main`, MPI und das
GPU-Backend. Für eine Installation durch einen Administrator unter `/opt`,
die alle Benutzer teilen, mit mehreren Versionen nebeneinander, siehe
[Gemeinsame Installation unter Linux](#shared-install-on-linux).
Diese Seite listet jedes Werkzeug auf, das unter macOS, Linux und Windows
zu installieren ist, mit den Befehlen, sodass ein frischer Rechner in einem
Durchgang zu einem funktionierenden `foehn` kommt. Siehe auch
[Einen Assistenten anbinden](agents.md) und
[Fehlerbehebung](troubleshooting.md).

Inhalt: [Was du brauchst](#what-you-need) ·
[macOS](#macos) · [Linux](#linux) · [Windows](#windows) ·
[Bauen](#build) · [Python, Gmsh und die Beispielskripte](#python-gmsh-and-the-example-scripts) ·
[Optional: MPI und GPU](#optional-mpi-and-gpu) ·
[Gemeinsame Installation unter Linux](#shared-install-on-linux) ·
[Die Installation prüfen](#check-the-installation) · [Aktualisieren](#update)

## Was du brauchst {#what-you-need}

| Werkzeug | Gebraucht für | Erforderlich |
|---|---|---|
| Rust 1.89 oder neuer (rustup) | den Bau von Foehncraft | ja |
| C- und C++-Compiler | HDF5, METIS und BLAKE3, beim ersten Bau aus dem Quelltext gebaut | ja |
| CMake 3.10 oder neuer | die Builds von HDF5 und METIS | ja |
| Git | das Klonen des Repositorys | ja |
| Python 3.11 oder neuer (3.12 in der CI) | das Python-Paket, die Netz-Beispielskripte, Diagramme und Studien | für Skripte |
| Gmsh-Python-Modul (`pip install gmsh`) | die Netzskripte in `examples/meshes/`, `examples/applications/*/mesh.py` und einige Studien | für diese Skripte |
| Open MPI und libclang | Läufe auf mehreren MPI-Rängen (`--features mpi`) | optional |
| NVIDIA-Treiber | das NVIDIA-GPU-Backend (`--features cuda`; kein CUDA-Toolkit nötig) | optional |
| ROCm 6.2 oder neuer (Linux) oder das HIP SDK (Windows) | das AMD-GPU-Backend (`--features hip`; nur zur Laufzeit, der Bau braucht keines von beiden) | optional |

Du brauchst **kein** HDF5, METIS oder das Gmsh-Programm im System:
Foehncraft baut HDF5 und METIS selbst (dafür ist CMake da) und liest
Gmsh-`.msh`-Dateien mit einem eigenen Leser. Gmsh braucht man nur, um mit
den Skripten in `examples/` neue Netze zu *erzeugen*.

Die CI baut und testet auf `ubuntu-latest`, `macos-latest` und
`windows-latest` mit genau diesen Werkzeugen (die GitHub-Runner bringen
CMake und die C-Compiler mit; die CI fügt nur Open MPI für den MPI-Job
hinzu).

## macOS {#macos}

1. Die Xcode Command Line Tools (C- und C++-Compiler, Git, libclang):

   ```
   xcode-select --install
   ```

2. [Homebrew](https://brew.sh), falls du es noch nicht hast:

   ```
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

3. CMake und Python:

   ```
   brew install cmake python@3.12
   ```

4. Rust mit rustup (nimm die Standardinstallation), dann öffne ein neues
   Terminal:

   ```
   curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
   rustc --version          # 1.89 oder neuer; sonst: rustup update stable
   cmake --version
   ```

   Mit einem Rust von Homebrew (`brew install rust`) statt rustup prüfe die
   Version genauso.

Weiter mit [Bauen](#build).

## Linux {#linux}

### Ubuntu und Debian {#ubuntu-and-debian}

```
sudo apt update
sudo apt install build-essential cmake git curl python3 python3-venv python3-pip
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
rustc --version          # 1.89 oder neuer; sonst: rustup update stable
```

### Fedora, RHEL, Rocky und Alma {#fedora-rhel-rocky-and-alma}

```
sudo dnf install gcc gcc-c++ make cmake git curl python3 python3-pip
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
rustc --version
```

(Die Ubuntu-Befehle sind die auf Ubuntu 24.04 geprüften; die
Paketnamen für Fedora sind die üblichen Entsprechungen.)

Diese Befehle installieren Rust für deinen eigenen Benutzer (rustup legt es
nach `~/.cargo`). Um Foehncraft einmal für alle Benutzer eines Rechners zu
installieren, als root, siehe
[Gemeinsame Installation unter Linux](#shared-install-on-linux).

Weiter mit [Bauen](#build).

## Windows {#windows}

Verwende PowerShell. Die Befehle nutzen `winget`, das in Windows 10 und 11
enthalten ist.

1. Die Visual Studio C++ Build Tools (der MSVC-Compiler und -Linker, den
   Rust und der HDF5-Bau brauchen):

   ```
   winget install --id Microsoft.VisualStudio.2022.BuildTools -e --override "--quiet --wait --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended"
   ```

   (`rustup-init.exe` im nächsten Schritt bietet an, sie ebenfalls zu
   installieren, falls du das hier überspringst.)

2. Rust, CMake, Git und Python:

   ```
   winget install --id Rustlang.Rustup -e
   winget install --id Kitware.CMake -e
   winget install --id Git.Git -e
   winget install --id Python.Python.3.12 -e
   ```

3. Schließe PowerShell und öffne ein neues (damit der neue `PATH` gilt),
   dann prüfe:

   ```
   rustc --version          # 1.89 oder neuer; sonst: rustup update stable
   cmake --version
   git --version
   py --version
   ```

Mit [Chocolatey](https://chocolatey.org) statt winget:
`choco install rustup.install git python visualstudio2022buildtools visualstudio2022-workload-vctools` und
`choco install cmake --installargs 'ADD_CMAKE_TO_PATH=System'` (ohne dieses
Argument kommt CMake nicht in den `PATH`).

Weiter mit [Bauen](#build). In den folgenden Befehlen heißt das Programm
`target\release\foehn.exe`; PowerShell akzeptiert die `/`-Pfade wie
geschrieben.

## Bauen {#build}

Auf allen drei Systemen, in einem Terminal (unter Windows PowerShell):

```
git clone https://github.com/chiefenne/Foehncraft.git
cd Foehncraft
git checkout v2.0.0          # optional: das Release statt main
cargo build --release --locked -p foehncraft-cli
target/release/foehn info
```

Um ein Release statt `main` zu bauen, checke vor dem Bau seinen Tag aus
(`git tag` listet sie auf, zum Beispiel `git checkout v1.0.1`).

Der erste Bau dauert einige Minuten (HDF5 und METIS werden aus dem
Quelltext kompiliert); spätere Builds sind schnell. Um `foehn` aus jedem
Ordner aufzurufen, installiere es nach `~/.cargo/bin`, das rustup in deinen
`PATH` setzt:

```
cargo install --locked --path crates/foehncraft-cli
foehn info
```

Ohne die C-Bibliotheken (keine VTKHDF-Ausgabe, keine Neustartdateien, keine
METIS-Zerlegung; kein CMake nötig):
`cargo build --release --locked -p foehncraft-cli --no-default-features`.

## Python, Gmsh und die Beispielskripte {#python-gmsh-and-the-example-scripts}

Die Skripte in `examples/` und `tools/` sind Python. Lege einmal eine
virtuelle Umgebung an, im Ordner `Foehncraft`:

```
# macOS und Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Installiere dann, was die Skripte brauchen (innerhalb der virtuellen
Umgebung; ein `pip install` direkt in das System-Python bricht unter
Debian 12 und neuer, Ubuntu 23.04 und neuer und Fedora mit
`externally-managed-environment` ab):

```
pip install gmsh numpy matplotlib h5py      # Netzskripte, Diagramme, Felder
pip install ./python                        # das Python-Paket foehncraft (baut das Rust-Modul)
```

- **Gmsh** kommt als pip-Paket `gmsh` (die Gmsh-Bibliothek mit ihrer
  Python-API); ein eigenes Gmsh-Programm ist nicht nötig. Prüfe es mit
  `python -c "import gmsh; gmsh.initialize(); print(gmsh.__version__); gmsh.finalize()"`.
- **Unter Linux** braucht das Paket `gmsh` einige OpenGL- und
  X11-Bibliotheken, auch ohne Desktop (sonst bricht `import gmsh` mit
  `OSError: libGLU.so.1: cannot open shared object file` ab):

  ```
  # Ubuntu und Debian
  sudo apt install libglu1-mesa libxcursor1 libxft2 libxinerama1 libgomp1
  # Fedora
  sudo dnf install mesa-libGLU libXcursor libXft libXinerama libgomp
  ```

- `pip install ./python` baut das native Modul mit maturin und braucht
  daher die Rust- und CMake-Einrichtung von oben; Extras:
  `pip install "./python[fields]"` (h5py, numpy), `"./python[study]"`
  (scipy). Siehe [Rezept 33](recipes/python.md#python-api).
- Einige Skripte nennen in ihren ersten Zeilen weitere Pakete (zum Beispiel
  `scipy`, `pyvista`, `pillow`, `sympy`); installiere sie genauso.

Ein erstes Netz, um Gmsh zu prüfen:

```
python examples/meshes/mixer.py --out output/mixer_mesh
```

## Optional: MPI und GPU {#optional-mpi-and-gpu}

**MPI** (`foehn run --ranks N`, mehrere Prozesse) braucht Open MPI und
libclang (für die Bindings):

```
# macOS (libclang kommt mit den Xcode Command Line Tools)
brew install open-mpi
# Ubuntu und Debian
sudo apt install libopenmpi-dev openmpi-bin libclang-dev
# Fedora (dann das Modul laden: module load mpi/openmpi-x86_64)
sudo dnf install openmpi-devel clang-devel
```

```
cargo build --release --locked -p foehncraft-cli --features mpi
mpirun -n 4 target/release/foehn flow examples/cases/flow/ranks_run_channel.toml --out output/ranks
```

Füge `--oversubscribe` zu `mpirun` hinzu, wenn der Rechner weniger Kerne
als Ränge hat. Die CI testet MPI unter Linux und macOS; unter Windows wird
MPI nicht gebaut oder getestet.

**GPU**: `cargo build --release --locked -p foehncraft-cli --features cuda`
braucht zur Laufzeit einen NVIDIA-Treiber und zum Bauen kein CUDA-Toolkit.
Die GPU-Kernel selbst brauchen Nightly-Rust (siehe `gpu/ptx-kernels`); die
Colab-Notebooks in `tools/` zeigen eine funktionierende Einrichtung.

**AMD-GPU** (L16): `cargo build --release --locked -p foehncraft-cli --features hip`
braucht zum Bauen kein ROCm; ein Lauf lädt die HIP-Laufzeit (`libamdhip64`)
von ROCm 6.2 oder neuer unter Linux oder des HIP SDK unter Windows. Baue
die Kernel mit `python3 gpu/ptx-kernels/build.py --amd` (Nightly-Rust, etwa
40 s je GPU-Familie) und starte mit `--backend hip`; beide Features können
in einem Build stecken. ROCm unterstützt Instinct-Karten und neuere
Radeon-Karten; `rocminfo | grep gfx` nennt die Architektur deiner GPU. Für
macOS gibt es kein ROCm, eine AMD-GPU in einem Mac ist also nicht nutzbar
([Rezept](recipes/gpu.md#amd-gpu)).

## Gemeinsame Installation unter Linux {#shared-install-on-linux}

Seit Dezember 2026 ist der Standard der gemeinsame Ordner
`/opt/foehncraft/Foehncraft` (die drei Programme nebeneinander unter
`/opt/foehncraft`, wie bei der Systeminstallation von Kraxn). Eine frühere
Installation unter `/opt/Foehncraft` funktioniert weiter: Gib
`--prefix /opt/Foehncraft` an, um dort Versionen hinzuzufügen oder zu
wechseln.

Wer die Installation lesen darf: Das Skript setzt die Rechte selbst, deine
`umask` (etwa 0007) spielt also keine Rolle. Standard: Ordner 755, Dateien
644, Programme 755. `--group cfd` beschränkt sie auf eine Gruppe (750/640,
Eigentümer `cfd`); `--dir-mode` und `--file-mode` setzen eigene oktale
Rechte. Rechte, mit denen jeder Benutzer schreiben könnte, und Rechte, die
dich aussperren, werden abgelehnt.

Für einen Rechner (oder eine Gruppe von Rechnern, die denselben Ordner
einbinden), auf dem ein Administrator Foehncraft einmal als root installiert
und jeder Benutzer es ausführt: derselbe Gedanke wie bei einem
kommerziellen Code unter `/opt/<Hersteller>/<Release>/`. Mehrere Versionen
bleiben nebeneinander installiert, und jeder Benutzer wählt eine.

```
/opt/foehncraft/Foehncraft/
  1.2.0/bin/foehn            das Programm
  1.2.0/venv/                Python mit gmsh, numpy, matplotlib, h5py
  1.2.0/src/                 der Quellbaum von v1.2.0 (examples/, tools/), optional
  1.2.0/env.sh, env.csh      diese Version einschalten (bash/zsh, csh/tcsh)
  1.3.0/...                  die nächste Version, daneben
  current -> 1.2.0           die Standardversion
  use.sh                     definiert den Befehl foehncraft-use (bash, zsh)
  modulefiles/foehncraft/    Modul-Dateien (Environment Modules, Lmod)
  rust/                      nur für einen Bau aus dem Quelltext mit --install-rust
```

Zwei Dinge gehen schief, wenn du die Schritte für einen einzelnen Benutzer
als root ausführst:

- **rustup installiert Rust für einen Benutzer** (nach `~/.cargo` dessen,
  der es ausführt), ein als root installiertes Rust wird von anderen
  Benutzern also nicht gefunden. Mit den Release-Programmen ist kein Rust
  nötig; für einen Bau aus dem Quelltext siehe
  [unten](#build-from-source-into-opt).
- **`pip install` in das System-Python bricht mit
  `error: externally-managed-environment` ab** unter Debian 12 und 13,
  Ubuntu 23.04 und neuer und Fedora (PEP 668). Verwende eine virtuelle
  Umgebung je Version oder die Pakete der Distribution, wie unten. Nimm
  nicht `--break-system-packages`: Es kann Werkzeuge des Systems selbst
  beschädigen.

### Mit dem Installationsskript {#with-the-install-script}

[`tools/install-shared.sh`](../tools/install-shared.sh) führt jeden der
folgenden Schritte aus; `--dry-run` gibt sie aus, ohne etwas zu ändern,
`--help` listet die Optionen. Als root:

```
curl -fsSLO https://raw.githubusercontent.com/chiefenne/Foehncraft/main/tools/install-shared.sh
bash install-shared.sh --dry-run                 # was es tun würde
bash install-shared.sh                           # das neueste Release
bash install-shared.sh --version 1.2.0 --with-source   # ein bestimmtes Release, mit examples/
```

Was es tut (das neueste Release, außer bei `--version`; Präfix
`/opt/foehncraft/Foehncraft`, außer bei `--prefix`):

1. lädt `foehncraft-<version>-linux-<x86_64|aarch64>.tar.gz` (für diesen
   Rechner) und `SHA256SUMS.txt` vom Release herunter, prüft die
   Prüfsumme und legt `foehn` in `<version>/bin/` (`--tarball FILE`
   installiert eine Datei, die du heruntergeladen hast, für einen Rechner
   ohne Internet);
2. mit `--with-source` klont es den Tag nach `<version>/src/` (die
   Beispielskripte und -fälle liegen dort, nicht im Release-Archiv);
3. Python, `--python venv` (Standard): installiert `python3-venv` und die
   Bibliotheken, die das Gmsh-Modul lädt (`libglu1-mesa libxcursor1 libxft2
   libxinerama1 libgomp1`, oder die Fedora-Namen) mit apt oder dnf, legt
   dann `<version>/venv` an und installiert dort `gmsh numpy matplotlib
   h5py` mit pip; `--python system` installiert stattdessen die Pakete der
   Distribution (gar kein pip); `--python none` überspringt Python;
4. schreibt `env.sh`, `env.csh`, die Modul-Datei und `use.sh`, macht die
   neue Version zur Standardversion (`current`; `--no-current` behält die
   alte), macht alles für alle Benutzer lesbar und führt `foehn info` aus.

`--no-system-deps` lässt apt und dnf in Ruhe und gibt nur aus, was fehlt.
Die Release-Programme sind für x86-64 gebaut und, ab v1.4.0,
für aarch64 (64-Bit-ARM), und brauchen glibc 2.28 oder neuer (RHEL, Rocky
und Alma 8 und 9, Debian 11 bis 13, Ubuntu 20.04 und neuer); v1.2.0 selbst
braucht noch glibc 2.39 (Debian 13, Ubuntu 24.04). Baue auf älteren
Systemen oder auf ARM mit einem älteren Release aus dem Quelltext.

### Python für eine gemeinsame Installation {#python-for-a-shared-install}

**Eine virtuelle Umgebung je Version** (Standard, `--python venv`): Das
System-Python bleibt, wie es ist, jede Foehncraft-Version hat die
Paketversionen, mit denen sie installiert wurde, und Benutzer brauchen
kein pip. Von Hand:

```
apt install python3-venv libglu1-mesa libxcursor1 libxft2 libxinerama1 libgomp1
python3 -m venv /opt/foehncraft/Foehncraft/1.2.0/venv
/opt/foehncraft/Foehncraft/1.2.0/venv/bin/pip install gmsh numpy matplotlib h5py
```

`env.sh` setzt `venv/bin` in den `PATH`, `python3` ist dann dieses Python,
mit den Modulen. Weitere Pakete, die einzelne Skripte nennen (`scipy`,
`pyvista` ...): `/opt/foehncraft/Foehncraft/1.2.0/venv/bin/pip install scipy`.

**Die Pakete der Distribution** (`--python system`), wenn pip auf dem
Rechner nicht erlaubt ist; die Module gehören dann zum `python3` des
Systems:

```
# Debian und Ubuntu
apt install python3-numpy python3-matplotlib python3-h5py python3-gmsh
# Fedora
dnf install python3-numpy python3-matplotlib python3-h5py python3-gmsh
```

`apt show python3-gmsh` zeigt, welche Gmsh-Version die Distribution hat;
sie ist meist älter als die von pip. Ein Miniconda- oder Anaconda-Python
eines Benutzers spielt für beide Wege keine Rolle, solange es beim Lauf der
Skripte nicht als Erstes im `PATH` steht (`conda deactivate`).

### Aus dem Quelltext nach /opt bauen {#build-from-source-into-opt}

Für ein älteres Linux, ARM, MPI (`--features mpi`) oder Programme, die auf
die CPU eines Rechners abgestimmt sind. Das Ergebnis hat dasselbe Layout
wie oben, Benutzer wechseln die Versionen also genauso. Vollständig für
Debian 13 (Ubuntu genauso), als root:

```
apt install build-essential cmake git curl python3 python3-venv \
            libglu1-mesa libxcursor1 libxft2 libxinerama1 libgomp1
# für --features mpi außerdem: libopenmpi-dev openmpi-bin libclang-dev

curl -fsSLO https://raw.githubusercontent.com/chiefenne/Foehncraft/main/tools/install-shared.sh
bash install-shared.sh --version 1.2.0 --build --install-rust --native
```

- `--build` klont den Tag nach `<version>/src/` und führt
  `cargo install --locked --root /opt/foehncraft/Foehncraft/<version>` für `foehn`
  aus; mit `--python venv` installiert es auch das
  [Python-Paket](recipes/python.md#python-api) (`pip install ./python`,
  das das Rust-Modul baut) in das venv. Die Build-Dateien liegen in einem
  temporären Ordner, der am Ende entfernt wird.
- `--install-rust` installiert Rust systemweit nach `/opt/foehncraft/Foehncraft/rust`
  (`RUSTUP_HOME` und `CARGO_HOME` dort, für alle lesbar), wenn kein `cargo`
  im `PATH` ist. Ein späteres `--build` verwendet es wieder; aktualisiere
  es mit
  `RUSTUP_HOME=/opt/foehncraft/Foehncraft/rust/rustup CARGO_HOME=/opt/foehncraft/Foehncraft/rust/cargo /opt/foehncraft/Foehncraft/rust/cargo/bin/rustup update stable`.
  Benutzer brauchen es nie: Die Programme brauchen zum Laufen kein Rust.
- `--native` optimiert für die CPU des Build-Rechners
  (`-C target-cpu=native`); die Programme können dann auf einer anderen CPU
  mit „illegal instruction" abbrechen, lass es also weg, wenn der Ordner von
  verschiedenen Rechnern geteilt wird.
- `--features mpi` baut die MPI-Version (`foehn run --ranks N`, siehe
  [MPI](#optional-mpi-and-gpu)).

Fedora, RHEL, Rocky und Alma: dasselbe mit
`dnf install gcc gcc-c++ make cmake git curl python3 mesa-libGLU libXcursor libXft libXinerama libgomp`
(und `openmpi-devel clang-devel` für MPI).

### Mehrere Versionen nebeneinander {#several-versions-side-by-side}

Jede Version ist ein eigener Ordner; die Installation einer ändert nie eine
andere. Benutzer wechseln in ihrer Shell:

```
source /opt/foehncraft/Foehncraft/use.sh       # einmal je Shell, oder beim Login, siehe unten
foehncraft-use                      # listet: 1.1.0, 1.2.0 (default) (active)
foehncraft-use 1.1.0                # diese Shell läuft jetzt mit 1.1.0
foehncraft-use default              # zurück zur Standardversion
```

Mit Environment Modules oder Lmod:

```
module use /opt/foehncraft/Foehncraft/modulefiles
module avail foehncraft
module load foehncraft/1.1.0        # oder: module load foehncraft (die Standardversion)
module switch foehncraft/1.2.0
```

csh und tcsh: `source /opt/foehncraft/Foehncraft/1.1.0/env.csh`. In einem Skript oder
einem Batch-Job legt `source /opt/foehncraft/Foehncraft/1.1.0/env.sh` (oder der
direkte Aufruf von `/opt/foehncraft/Foehncraft/1.1.0/bin/foehn`) die Version für diesen
Job fest.

Der Administrator, als root:

```
ln -s /opt/foehncraft/Foehncraft/use.sh /etc/profile.d/foehncraft.sh   # Standardversion bei jedem Login an
bash install-shared.sh --list                                # installierte Versionen
bash install-shared.sh --activate 1.1.0                      # 1.1.0 zur Standardversion machen
```

Eine Version wird entfernt, indem man ihren Ordner und ihre Modul-Datei
löscht (`/opt/foehncraft/Foehncraft/1.1.0`,
`/opt/foehncraft/Foehncraft/modulefiles/foehncraft/1.1.0`); setze die Standardversion
vorher auf eine andere, wenn sie dorthin zeigte.

## Die Installation prüfen {#check-the-installation}

```
foehn info                                    # Version, Commit, Features, Plattform
foehn commands | head                         # der Werkzeugkatalog
foehn flow examples/cases/flow/cavity_re100.toml --out output/cavity
foehn mcp --read-root . --write-root output < /dev/null   # startet und endet sofort
```

(Ohne `cargo install` schreibe `target/release/foehn` für `foehn`. Unter
Windows lass `| head` und `< /dev/null` weg.)

## Aktualisieren {#update}

```
git checkout main && git pull --ff-only
cargo build --release --locked -p foehncraft-cli
foehn info                                    # der neue Commit
```

Hast du es mit `cargo install` installiert, führe das erneut aus, und
`pip install ./python` erneut für das Python-Paket. Ein Assistenten-Host
lässt den alten Server weiterlaufen, bis du den Host oder den Server
neu startest. Nach `rustup update stable` ist nichts weiter nötig.

Nach einem Update:

- `foehn case upgrade FILE` bringt Fall-Dateien eines älteren Fallformats
  auf das aktuelle (`--write` schreibt sie um und behält ihre Kommentare).
- Ein Journal einer älteren Version lässt sich mit `foehn run --script`
  wiederholen; ein Aufruf, der anders endet, wird gemeldet (`TOOL005`).
- Das [Changelog](../CHANGELOG.md) listet, was sich geändert hat; der Teil
  „Unreleased" ist auf `main`, aber noch in keinem Release.

## Probleme beim ersten Bau {#problems-on-a-first-build}

| Meldung | Ursache und Abhilfe |
|---|---|
| `failed to execute command: ... "cmake"` oder `is cmake not installed?` | CMake fehlt oder ist nicht im `PATH`: installiere es wie oben, öffne ein neues Terminal. |
| `linker 'cc' not found` (Linux), `link.exe not found` (Windows) | Kein C-Compiler: `build-essential` / `gcc`, oder die Visual Studio C++ Build Tools. |
| `error: package ... requires rustc 1.89` | `rustup update stable`. |
| `Unable to find libclang` | Nur mit `--features mpi`: installiere `libclang-dev` (Ubuntu) oder `clang-devel` (Fedora). |
| `OSError: libGLU.so.1` bei `import gmsh` | Die Linux-Bibliotheken aus dem Gmsh-Abschnitt oben. |
| `error: externally-managed-environment` bei `pip install` | pip in das System-Python (PEP 668): nimm die virtuelle Umgebung von oben, oder für alle Benutzer [ein venv je Version](#python-for-a-shared-install); nie `--break-system-packages`. |
| `rustc` oder `cargo` für einen Benutzer nicht gefunden, nachdem Rust als root installiert wurde | rustup installiert nur für einen Benutzer: installiere es als dieser Benutzer, oder siehe [Aus dem Quelltext nach /opt bauen](#build-from-source-into-opt). |
| `version 'GLIBC_2.39' not found` beim Start eines Release-Programms | Das Linux ist älter als der Build dieses Releases: ein neueres Release (jedes Release nach v1.2.0 braucht glibc 2.28 oder neuer), oder [aus dem Quelltext bauen](#build-from-source-into-opt). |
