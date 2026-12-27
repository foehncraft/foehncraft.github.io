---
source_sha256: 53eb8fe24580a25cd9a95df0d5424c847c78bddd43855ab30cabaaf28c25a1d8
---
# Tutorial: dein erstes Netz {#tutorial-your-first-mesh}

Das dauert etwa zehn Minuten. Du baust Foehncraft, erzeugst ein kleines
polyedrisches Netz, prüfst es, zerlegst es in Teile und siehst es dir in
ParaView an. (Um eine Strömung zu rechnen, von der STL-Datei bis zum Bild,
nimm den [Schnellstart](quickstart.md).) Das ist der kürzeste Weg durch den Code; die
[Beispielgalerie](gallery.md) zeigt die Ergebnisse, und die
[Rezepte](recipes.md) beschreiben die übrigen Aufgaben.

## 1. Bauen {#1-build}

Du brauchst Rust 1.89 oder neuer, einen C-Compiler und CMake (siehe
[Rezept 1](recipes/benchmarks.md#g1-cpu)).

```
git clone https://github.com/chiefenne/Foehncraft.git && cd Foehncraft
cargo build --release -p foehncraft-cli
target/release/foehn info
```

## 2. Ein Netz erzeugen, prüfen und schreiben {#2-generate-check-and-write-a-mesh}

```
target/release/foehn mesh examples/cases/mesh/poly_partition.toml
```

Das erzeugt ein polyedrisches Netz des Einheitswürfels (2 197 Zellen),
teilt es mit METIS in vier Teile und schreibt den Bericht nach
`output/poly_partition/mesh_report.md`. Öffne den Bericht: Das Urteil sollte
**valid** lauten, und das Gesamtvolumen sollte 1 sein.

## 3. Unabhängig prüfen {#3-check-it-independently}

```
pip install vtk numpy
python3 -m tools.check.vtkhdf output/poly_partition/mesh.vtkhdf
```

Die Prüfung liest die Datei mit VTK, der Bibliothek, die auch ParaView
verwendet, und vergleicht die Zellvolumina mit denen, die Foehncraft
geschrieben hat. Ein relativer Unterschied um 1e-15 bedeutet, dass die Datei
stimmt.

## 4. In ParaView ansehen {#4-look-at-it-in-paraview}

Öffne `output/poly_partition/mesh.vtkhdf` in ParaView 5.13 oder neuer. Färbe
die Zellen nach `rank`, um die vier Teile zu sehen, oder nach `volume`. Der
Block `internal` enthält die Zellen, die Randblöcke die Wände.

Wie es weitergeht:

- ändere das Netz in `examples/cases/mesh/poly_partition.toml`, zum Beispiel
  `perturb` oder `cells`, und rechne erneut;
- probiere die anderen Netztypen mit [`poly_box.toml`](cases/meshes.md#meshes-examplescasesmesh)
  aus oder lies eine Gmsh-Datei wie in [Rezept 8](recipes/meshes.md#mesh-gmsh);
- sieh dir in der [Galerie](gallery.md) an, wofür das Netz taugt.

[↑ nach oben](#tutorial-your-first-mesh)
