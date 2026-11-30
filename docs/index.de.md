---
template: home.html
title: FoehnCraft · Open-Source-CFD
hide:
  - navigation
  - toc
  - footer
hero:
  image: hero/spray-g-t0400.jpg
  alt: Die Strahlen des ECN-Spray-G-Injektors bei 0,4 ms, Tropfen als Kugeln, nach Durchmesser skaliert und nach Geschwindigkeit eingefärbt
  credit: ECN Spray G · t = 0,400 ms
  kicker: v1.4.0 · rust · gpu · mit
  title: CFD in Industriequalität.
  title_muted: Open Source.
  lead: Ein universeller CFD-Löser, geschrieben in Rust und gebaut für moderne GPUs, Fall für Fall an veröffentlichten Daten verifiziert.
  primary:
    label: Erste Schritte
    href: foehncraft/
  secondary:
    label: Verifikationsstatus
    href: https://github.com/chiefenne/Foehncraft/blob/main/docs/verification/status.md
install:
  comment: mit Kraxn installieren, dann prüfen
  text: Ein Installer für macOS, Windows und Linux. Kein Rust, kein Python, kein Paketmanager nötig.
  link: Kraxn holen
toolchain:
  title: Die Werkzeugkette
  tools:
    - name: FoehnCraft
      logo: foehncraft.png
      text: Der Löser. Strömung, Wärme, Sprays, reagierende Strömung und Strahlung auf CPUs und NVIDIA-GPUs.
      label: Der Falke
      color: var(--craft-falcon)
      href: foehncraft/
    - name: KoflCraft
      logo: koflcraft.png
      text: Der Vernetzer. Polyedernetze für CFD und Multiphysik-Simulationen.
      label: Der Hirsch
      color: var(--craft-stag)
      href: koflcraft/
    - name: MurmelCraft
      logo: murmelcraft.png
      text: Der Viewer. Netze und Ergebnisse am Desktop, auf der Kommandozeile und über MCP.
      label: Das Murmeltier
      color: var(--craft-marmot)
      href: murmelcraft/
    - name: Kraxn
      logo: kraxn.png
      text: "Der Installer. Tirolerisch für das Traggestell am Rücken: Sie trägt die drei den Berg hinauf."
      label: Die Kraxe
      color: var(--craft-frame)
      href: kraxn/
capabilities:
  title: Was heute funktioniert
  cells:
    - key: strömung
      text: Inkompressibel und Low-Mach, laminar und RANS
    - key: wärme
      text: Energiegleichung, konjugierter Wärmeübergang, Auftrieb
    - key: maschinen
      text: Rotierende Maschinen und verformbare Netze
    - key: multiphysik
      text: Lagrange-Sprays, Spezies, reagierende Strömungen
    - key: strahlung
      text: Monte-Carlo-Strahlung, Wasser- und Dampfkreisläufe
    - key: hardware
      text: CPUs, NVIDIA-GPUs und mehrere MPI-Ränge
gallery:
  title: Galerie
  link: alle Fälle
  href: https://github.com/chiefenne/Foehncraft/blob/main/docs/gallery.md
  pictures:
    - image: foehncraft.jpg
      alt: Stromlinien durch einen Rohrbündel-Wärmetauscher mit Umlenkblechen, nach Luftgeschwindigkeit eingefärbt
      label: FoehnCraft · lösen
      color: var(--craft-falcon)
      caption: Luft durch einen Wärmetauscher mit Umlenkblechen, nach Geschwindigkeit eingefärbt
    - image: koflcraft.jpg
      alt: "Schnitt durch ein Polyedernetz um Rohre: grüne geclippte Voronoi-Zellen mit dünnen Prismenschichten an den orangen Rohrwänden"
      label: KoflCraft · vernetzen
      color: var(--craft-stag)
      caption: Prismenschichten auf einem geclippten Voronoi-Netz
    - image: murmelcraft.jpg
      alt: MurmelCraft zeigt einen Schnitt durch das FoehnCraft-Ergebnis eines Wärmetauschermantels, nach Geschwindigkeit eingefärbt, mit Pfeilen für die Strömung
      label: MurmelCraft · ansehen
      color: var(--craft-marmot)
      caption: Ein Ergebnis des Lösers, geschnitten und nach Geschwindigkeit eingefärbt
    - image: kraxn.jpg
      alt: Das Kraxn-Installationsfenster mit MurmelCraft, KoflCraft und FoehnCraft
      label: Kraxn · installieren
      color: var(--craft-frame)
      caption: Ein Fenster installiert die ganze Familie
---
