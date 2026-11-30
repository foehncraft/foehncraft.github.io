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
agents:
  title: Gemacht für Assistenten
  lead: Jedes Werkzeug der Familie ist auch ein Werkzeug für einen KI-Assistenten. FoehnCraft, KoflCraft und MurmelCraft haben je einen MCP-Server, der genau die Aktionen der Kommandozeile und des Fensters anbietet, nichts Verstecktes und nichts Zusätzliches. Frag in normaler Sprache; der Assistent vernetzt, rechnet, schaut und berichtet, mit den Einschränkungen jedes Ergebnisses zuerst.
  cells:
    - key: foehn mcp
      color: var(--craft-falcon)
      text: Einen Fall prüfen, die Kosten eines Laufs sehen, ihn unter selbst gesetzten Grenzen starten, beobachten und steuern, die Zusammenfassung lesen. Jeder Aufruf wird protokolliert und lässt sich ohne Fenster wiederholen.
    - key: kofl mcp
      color: var(--craft-stag)
      text: Eine STL-Datei oder eine Block-Topologie vernetzen, die Qualität prüfen, Größenquellen und Patches setzen. Jede Antwort trägt ihre Belege und ihre Einschränkungen.
    - key: murmel mcp
      color: var(--craft-marmot)
      text: Ein Netz oder ein Ergebnis öffnen, schneiden, einfärben, sondieren und aus den Zahlen antworten. Dieselben Werkzeuge, die die Knöpfe des Fensters aufrufen.
  chat:
    you: du
    claude: assistent
    ask: Öffne das FoehnCraft-Ergebnis des Manifold und zeig mir, wie die Luft durch die Box strömt. Gibt es eine Rezirkulation?
    answer: Ja, zwei. Der Krümmer liefert einen Strahl, der die Box durchquert und die gegenüberliegende Wand erreicht; dort teilt er sich und läuft auf beiden Seiten mit etwa 0,01 m/s zurück, einem Fünftel der Einlassgeschwindigkeit.
    note: Ein aufgezeichneter Chat mit MurmelCraft, elf Werkzeugaufrufe, niemand hat geklickt.
  links:
    - label: So arbeiten Agents hier
      href: agents/
    - label: Einen Assistenten anschließen
      href: foehncraft/agents/
    - label: Chats mit MurmelCraft
      href: murmelcraft/chats/
    - label: Chats mit KoflCraft
      href: koflcraft/chats/
roadmap:
  title: Lernen und Optimieren
  lead: Nach „frag im Chat“ kommt „lass es ein besseres Design finden“. Drei Arbeitslinien, jede mit ihrem ehrlichen Stand heute.
  entries:
    - key: gelernte Modelle
      state: planned
      status: geplant
      text: Gelernte Schließungskorrekturen und Surrogate für Entwurfsstudien, außerhalb des Lösers. Ein Modell kommt als Feld oder als geschlossener Ausdruck herein, die Läufe bleiben reproduzierbar; FoehnCraft liefert die Daten und beurteilt das Ergebnis.
      link: die Bewertung
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step20-data-driven-models.md
    - key: Adjungierte
      state: started
      status: erste Stufe auf main
      text: Die diskrete Adjungierte liefert den Gradienten eines Strömungs- oder Wärmeübergangsergebnisses nach vielen Entwurfsparametern zum Preis eines weiteren Laufs. Das Residuum als ein Aufruf und der Rückwärtsdurchlauf des Impulskerns sind drin und gegen finite Differenzen geprüft; die Lösung folgt.
      link: der Plan
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step27-adjoint-solver.md
    - key: Topologieoptimierung
      state: planned
      status: geplant
      text: Wo soll überhaupt Material sein? Ein Brinkman-Dichtefeld auf festem Netz, getrieben von den Gradienten der Adjungierten, als erste Stufe der Entwurfsoptimierung. Penalisierte eingetauchte Körper gibt es auf main schon.
      link: die Strategie
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step26-design-optimization.md
---
