---
template: home.html
title: FoehnCraft · Open-Source-CFD
hide:
  - navigation
  - toc
  - footer
hero:
  image: hero/container.jpg
  video: hero/container.mp4
  alt: Gerendertes Video eines aufgeschnittenen Stahlcontainers – eine Wasserstoffflamme wächst an vier Frachtstapeln vorbei, geht in eine Detonation über, und eine Entlastungsplatte auf vier Schraubenfedern hebt vom Dach ab
  credit: Wasserstoff in einem beladenen Container · eine Demonstration, keine validierte Explosion
  kicker: v1.4.0 · rust · gpu · mit
  title: CFD in Industriequalität.
  title_muted: Open Source.
  lead: Ein universeller CFD-Löser, geschrieben in Rust und gebaut für moderne GPUs, Fall für Fall an veröffentlichten Daten verifiziert.
  primary:
    label: Schnellstart
    href: de/murmelcraft/quickstart/
  secondary:
    label: Verifikationsstatus
    href: https://github.com/chiefenne/Foehncraft/blob/main/docs/verification/status.md
demo:
  image: hero/three-rotors-end.jpg
  start: hero/three-rotors-start.jpg
  video: hero/three-rotors
  alt: Wirbelstärke in einem Behälter mit drei Rührern, die aus dem Stand anlaufen, drei gerade Schaufeln mit +10 rad/s, sieben gekrümmte mit +20 rad/s und fünf gerade, die sich mit −15 rad/s andersherum drehen
  credit: drei Rotoren · Gleitnetz · Wirbelstärke z
  kicker: foehn mcp
  title: Von einem Satz zu drehenden Rotoren
  lead: Ein Satz im Chat mit einem KI-Assistenten, der an foehn mcp hängt. Der Assistent schrieb das Netz-Skript und den Fall, prüfte das Netz, rechnete drei Gleitnetz-Rotoren und renderte die Wirbelstärke. Läufe warten im Chat auf deine Freigabe.
  chat:
    you: du
    prompt: Mach ein 2D-Gebiet mit drei Rotoren (3, 5, 7 Schaufeln), jeder dreht sich verschieden schnell, einer andersherum, und mach eine Animation der Wirbelstärke
    steps:
      - key: netz
        text: Gmsh-Skript geschrieben, 26 060 Zellen
      - key: prüfen
        text: foehn prüft das Netz, Qualität ok
      - key: freigabe
        text: du gibst den Lauf frei
      - key: lauf
        text: 800 Schritte auf 4 CPU-Kernen, etwa 10 min
      - key: bild
        text: Wirbelstärke mit ParaView animiert
    note: Ein echter Chat mit foehn mcp, nachgespielt. Keine Oberfläche, kein Netz von Hand, keine Falldatei getippt.
    link: Galerie 225
    href: foehncraft/gallery/flow/#curved-blades
showcases:
  - image: hero/heat-pipe.jpg
    alt: Schnitt durch ein flaches Kupfer-Wärmerohr über zwei Chips und einem Lamellenpaket. Eine Hälfte zeigt die Dochtoberfläche, rot wo Wasser über den Chips verdampft, blau wo der Dampf über den Lamellen kondensiert. Die andere Hälfte zeigt den Flüssigkeitsdruck im Docht mit Pfeilen der zurückströmenden Flüssigkeit. Stromlinien des Dampfes laufen von den Chips zum kalten Ende
    credit: flaches Wärmerohr · Kupfer, Wasser · zweilagiger Docht · Querschnitt 4× gegenüber der Länge vergrößert
    kicker: Phasenwechsel · poröser Docht · gekoppelte Wärmeübertragung
    title: Im Inneren eines Laptop-Wärmerohrs
    lead: Zwei Chips heizen ein geschlossenes, 2,5 mm dickes Kupferrohr. Wasser verdampft aus dem Docht, der Dampf strömt zum kalten Ende, kondensiert, und der Docht zieht die Flüssigkeit zurück. Eine Rechnung löst die Wand, beide Dochtlagen, den Dampf und den Phasenwechsel dazwischen. Betriebstemperatur und Druck sind Ergebnisse, keine Eingaben.
    facts:
      - value: 40 W
        text: von CPU und GPU, über 99,9 % als latente Wärme transportiert
      - value: 25 m/s
        text: Dampfgeschwindigkeit in einem 1,1 mm hohen Kern
      - value: 22 %
        text: der Kapillargrenze durch die Druckverluste von Flüssigkeit und Dampf genutzt
  - image: hero/particle-film.jpg
    video: hero/particle-film.mp4
    alt: Gerenderter Film in vier Szenen. Drei Zahnradwellen in einem aufgeschnittenen Getriebe schleudern goldenes Öl bis zur obersten Welle. Honig läuft aus vier Düsen nacheinander in vier Gläser. Ein Druckkopf legt eine neue Schicht aus türkisem Kunststoff auf die Spiralwand eines Lüftergehäuses. Drei Bahnen grauer Wärmeleitpaste auf einem Chip werden unter einer klaren Platte zu einer flachen Schicht gepresst
    credit: Flüssigkeiten berechnet, Umgebung gezeichnet · Zeitlupe · eine Demonstration, nicht mit Messungen verglichen
    kicker: Partikel ohne Netz · freie Oberflächen · bewegte Wände · zähe Flüssigkeiten
    title: Vier Flüssigkeiten, kein Netz
    lead: Getriebeöl, das drei Wellen hochschleudern, Honig in vier Gläser, eine gedruckte Schicht auf einem Lüftergehäuse, Wärmeleitpaste unter einer Platte. Die Flüssigkeit besteht aus Partikeln, die spritzen, fließen, haften und sich ausbreiten und auf Wände treffen, die sich drehen, pressen oder stillstehen. Dünnes Öl und steife Paste rechnet derselbe Löser.
    facts:
      - value: 205 210
        text: Ölpartikel im Getriebe, je 1,25 mm groß
      - value: 3 Fließgesetze
        text: konstante Viskosität für Öl und Honig, scherverdünnender Kunststoff, Paste mit Fließgrenze
      - value: "0"
        text: verlorene Partikel in den vier Rechnungen
  - image: hero/spray-g.jpg
    alt: Die acht Strahlen eines Benzininjektors in 3D, aufgeschnitten entlang der Ebene zweier Strahlen. Tropfen als Kugeln, nach ihrem Durchmesser gefärbt, große Flüssigkeitsballen an der Düse, die in eine Wolke kleiner Tropfen zerfallen, mit größeren Tropfen an den Strahlspitzen. Dahinter zeigt die Ebene auf einer Seite den Kraftstoffdampf, auf der anderen das durch Verdunstung gekühlte Gas
    credit: ECN Spray G · Isooktan, 8 Löcher · 0,4 ms nach Einspritzbeginn · Tropfen größer gezeichnet als in Wirklichkeit
    kicker: Sprays · Zerfall · Verdunstung · Zweiwege-Kopplung
    title: Acht Strahlen eines Benzininjektors
    lead: Isooktan tritt mit 200 bar aus acht Löchern in Stickstoff von 300 °C. Die Flüssigkeit zerfällt in Ballen, die Ballen in Tropfen, die Tropfen stoßen zusammen und verdunsten, und der Dampf kühlt das Gas um die Strahlen. Eine Rechnung des Spray G des Engine Combustion Network, verglichen mit seiner gemessenen Eindringtiefe.
    facts:
      - value: 24,2 mm
        text: Eindringtiefe der Flüssigkeit bei 0,4 ms, gemessen 23,8 mm
      - value: 11 Millionen
        text: Tropfen in den acht Strahlen, Sauterdurchmesser 10 µm
      - value: 141 °C
        text: kältestes Gas, durch Verdunstung von 300 °C abgekühlt
  - image: hero/heat-exchanger.jpg
    alt: Gestufter Schnitt durch einen Rohrbündel-Wärmeübertrager vor dunklem Hintergrund. In der vorderen Hälfte sind Mantel, Rohre und Lufteintrittsstutzen in der Mittelebene aufgeschnitten und zeigen die Lufttemperatur, 300 °C gelb im Eintrittsstutzen und kühler zwischen den Rohren, das Wasser in den Rohren nahe 20 °C in Blau und den Stahl in Grau. In der hinteren Hälfte winden sich nach der Temperatur gefärbte Stromlinien der Luft um die Umlenkbleche zum Austritt bei etwa 125 °C
    credit: Rohrbündel-Wärmeübertrager · Luft, Wasser, Kohlenstoffstahl · 478 000 Zellen · eine stationäre gekoppelte Rechnung
    kicker: gekoppelte Wärmeübertragung · zwei Fluide · Stahl
    title: Heiße Luft, Wasser und Stahl in einer Rechnung
    lead: Heiße Luft tritt mit 300 °C in den Mantel und windet sich um drei Umlenkbleche an sieben Wasserrohren vorbei. Luft, Wasser und jedes Stahlteil teilen ein Netz, jedes Fluid mit seinem eigenen Stoff und seinem eigenen Betriebsdruck. Die Wärme, die die Luft abgibt, der Verlust über den Mantel und die Wärme, die das Wasser aufnimmt, kommen aus derselben Rechnung.
    facts:
      - value: 1,72 kW
        text: gibt die Luft ab, abgekühlt von 300 °C auf 124 °C
      - value: 0,63
        text: Wirkungsgrad der Luftseite
      - value: 6 Zonen
        text: aus Luft, Wasser und Stahl in einem Netz, die Grenzflächen findet der Löser selbst
  - image: hero/sugar-dryer-cooler.jpg
    alt: Schnitt durch einen Wirbelschicht-Trockner-Kühler für Zucker, 1,6 m lang, 45 s nachdem feuchte Kristalle eingefüllt wurden. Unter dem Bett bringen rote Pfeile heiße Luft mit 80 °C in die Trocknerkammer und blaue Pfeile kühle Luft mit 20 °C in die Kühlerkammer. Die vordere Hälfte des Trocknerbetts ist nach der Feuchte der Kristalle gefärbt, trocken unter der Trocknungsfront und feucht darüber, mit vergrößerten Kristallen an der Oberfläche; die hintere Hälfte zeigt die Zuckertemperatur, etwa 50 °C oben und kalt am Boden des Kühlers. Stromlinien der feuchten Luft steigen aus dem Bett in die beiden Hauben und ihre Abzüge
    credit: Wirbelschicht-Trockner-Kühler · Zuckerkristalle, feuchte Luft · 56 880 Zellen · 45 s nach dem Start · Demonstration
    kicker: poröses Bett · Feuchte · zwei Temperaturen
    title: Zucker trocknen in der Wirbelschicht
    lead: Zucker verlässt die Zentrifugen mit einem Sirupfilm auf jedem Kristall, etwa 1 % Wasser. Heiße Luft mit 80 °C trocknet ihn im ersten Teil der Maschine, kühle Luft mit 20 °C kühlt ihn im zweiten. Eine Rechnung löst die Luft und das Kristallbett, jedes mit seiner eigenen Temperatur, und zeigt, wohin das Wasser geht und woher die Wärme dafür kommt, in der ersten Minute.
    facts:
      - value: 0,50 %
        text: mittlere Feuchte nach 45 s, von 1 % beim Start; die Trocknungsfront steht auf halber Höhe des Betts
      - value: 82 %
        text: relative Feuchte der Luft, die das Bett mit etwa 50 °C verlässt
      - value: 23 min
        text: für die erste Minute der Charge auf vier CPU-Kernen
  - image: hero/tube-boiling.jpg
    alt: Illustration eines beheizten Rohrs als Glasrohr, das nach rechts ansteigt, Wasser tritt links unten durch ein graues Rohr ein, Dampf und Wasser treten rechts oben aus. Die Flüssigkeitsgeschwindigkeit in der Ebene durch die Achse wächst von 1 auf 4 m/s, sechs Querschnitte zeigen die Flüssigkeitstemperatur von 193 °C am Eintritt bis zur Sättigung bei 284 °C, weiße Dampfblasen erscheinen nach einem Viertel der Länge an der Wand und füllen das obere Ende des Rohrs. Blaue Stromröhren des Wassers und goldene Pfeile laufen entlang des Rohrs, rote Pfeile markieren die Wärme in die Wand
    credit: Bartolomei et al. B-7 · Wasser, 6,8 MPa · Radius 20×, Blasen 14× vergrößert · Blasen dort gezeichnet, wo die Rechnung Dampf hat
    kicker: Zwei-Fluid-Modell · Wandsieden · IAPWS-IF97
    title: Sieden in einem beheizten Rohr
    lead: Wasser mit 6,8 MPa steigt durch ein 12-mm-Rohr, das auf 1,5 m beheizt wird. Es beginnt an der Wand zu sieden, während der Kern noch weit unter der Sättigung liegt, und der Dampf breitet sich zum Austritt hin bis zur Achse aus. Ein Zwei-Fluid-Modell mit Wandsieden nach Kurul und Podowski und Dampf nach IAPWS-IF97, verglichen mit dem gemessenen Dampfgehalt von Bartolomei et al. (1982).
    facts:
      - value: 1,13 MW/m²
        text: Wärmestromdichte in die Wand
      - value: 69 %
        text: Dampf nach Volumen am Austritt, Wasser tritt mit 193 °C ein
      - value: −0,129
        text: Gleichgewichts-Dampfgehalt beim Siedebeginn, gemessen −0,124
  - image: hero/stirred-tank.jpg
    alt: Schnitt durch einen Rührbehälter mit Strombrechern. Ein zum Betrachter hin ausgeschnittener Keil zeigt auf der linken Fläche die turbulente kinetische Energie und auf der rechten die Geschwindigkeit. Am Rührer zeigt ein Fenster den dreiflügeligen Hydrofoil-Rührer nach dem Druck gefärbt, den Spitzenwirbel jedes Flügels als Isofläche des Q-Kriteriums, den Begasungsring und die Geschwindigkeit in einer Ebene knapp unter dem Rührer
    credit: Rührbehälter T = 1 m · Wasser · 607 000 Zellen · mitbewegtes Bezugssystem · Demonstration
    kicker: Rotierende Maschinen · mitbewegtes Bezugssystem · k-ω SST
    title: Spitzenwirbel in einem Rührbehälter
    lead: Ein dreiflügeliger Hydrofoil-Rührer dreht mit 90 U/min in einem Behälter von 1 m mit drei Strombrechern, einem Begasungsring und einem Zulaufrohr. Er fördert das Wasser nach unten und außen über den gewölbten Boden; das Wasser steigt an der Wand auf und kehrt entlang der Welle zurück. Leistungs- und Förderkennzahl und wo der Behälter nicht mischt, kommen aus einer Rechnung.
    facts:
      - value: 0,30
        text: Leistungskennzahl
      - value: 0,45
        text: Förderkennzahl, abwärts durch die Ebene unter dem Rührer
      - value: 13 %
        text: des Volumens bewegt sich langsamer als 5 % der Umfangsgeschwindigkeit
  - image: hero/furnace.jpg
    alt: Schnitt durch einen Kastenofen vor dunklem Hintergrund, die vordere Hälfte in der Flammenebene abgenommen. Die Ebene zeigt die Gastemperatur der Flamme vom Brenner aus. Sieben gekühlte Rohre unter der Decke, der Boden und die hinteren Wände sind nach dem Netto-Strahlungswärmestrom in sie gefärbt. Pfade von Energiebündeln kreuzen den Raum, cyan vom Gas und magenta von den Wänden, und verblassen, während das Gas sie absorbiert; die Rauchgasöffnung ist an der Rückwand umrissen
    credit: Kastenofen 4 × 2 × 2,5 m · Flamme vorgegeben, Strahlung berechnet · 8 Millionen Bündel in einem Aufruf
    kicker: Strahlung · Monte Carlo · teilnehmendes Gas
    title: Strahlung in einem Ofen
    lead: Eine Flamme brennt in einer feuerfest ausgekleideten Kammer mit sieben gekühlten Rohren unter der Decke. Energiebündel verlassen Gas und Wände, werden an den Wänden reflektiert und verblassen, während das Gas sie absorbiert. Die Linien sind echte Bündel des Aufrufs, und die Farben auf Wänden und Rohren sind der Nettowärmestrom, den er berechnet.
    facts:
      - value: 712 kW
        text: nehmen die gekühlten Rohre auf
      - value: 102 kW/m²
        text: in die Rohre, gegenüber im Mittel etwa 35 kW/m² in Boden und Seitenwände
      - value: 8 Millionen
        text: Energiebündel in einem Aufruf des Monte-Carlo-Lösers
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
learn:
  title: Aus Daten lernen, ohne KI in den Löser zu legen
  lead: FoehnCraft lässt gelernte Modelle und Messungen eine Simulation verbessern, während der Löser exakt, reproduzierbar und nachvollziehbar bleibt. Modelle kommen nur als Felder herein, nie als Code, der im Löser läuft.
  image: features/inversion-backstep-sst.png
  alt: Rückwärts gerichtete Stufe, k-omega-SST mit und ohne das Korrekturfeld, das eine Ensemble-Kalman-Inversion aus den Daten von Driver und Seegmiller gefunden hat
  caption_title: Ein Turbulenzmodell an Messungen korrigieren, ohne Adjungierte.
  caption: "Eine Ensemble-Kalman-Inversion findet für k-ω SST an der rückwärts gerichteten Stufe ein Korrekturfeld aus den Daten von Driver & Seegmiller. Der Fehler der Wiederanlegelänge halbiert sich (von 8 % auf 4 %), und die Abweichung vom gemessenen Wanddruck sinkt um 40 % (C_p 0,98 → 0,58). Das sind etwa 15 Zeilen Python."
  plain:
    title: Einfach erklärt
    steps:
      - "Ein Standard-Turbulenzmodell (SST) trifft die Strömung hinter einer Stufe etwas daneben: Die Wirbelblase hinter der Stufe wird zu lang."
      - "Wir haben Messungen der echten Strömung aus einem Windkanalversuch (Driver & Seegmiller)."
      - "Das Verfahren probiert viele kleine Abwandlungen einer Korrektur aus, rechnet jede, vergleicht sie mit den Messungen und behält, was besser passt. Nach sechs Runden hat es sich eingeschwungen."
      - "Heraus kommt eine Korrekturkarte. Der Löser liest sie wie jede andere Eingabedatei. Gelerntes läuft nicht im Löser."
    read_title: So liest du das Bild
    read:
      - "Oben: die Korrekturkarte. Rot dreht die Erzeugung von Turbulenz hoch, Blau dreht sie herunter. Weiß heißt keine Änderung."
      - "Oben, Dreiecke: wo die Blase endet. Punkt = gemessen (6,26 Stufenhöhen), blau = Standardmodell (6,76), rot = korrigiert (6,01)."
      - "Mitte: Reibung und Wanddruck entlang der unteren Wand. Die rote Linie liegt näher an den schwarzen Messpunkten als die blaue."
      - "Unten: Geschwindigkeitsprofile in vier Abständen hinter der Stufe, derselbe Vergleich."
    note: Das Feld gehört zu dieser Strömung und diesen Messungen. Es zeigt das Verfahren, ein neues allgemeines Turbulenzmodell ist es nicht.
  use:
    title: Wofür ist das gut?
    cells:
      - key: Ein Modell für eine Strömungsklasse kalibrieren
        text: Wer immer wieder dieselbe Art Strömung rechnet, etwa abgelöste Innenströmungen in Diffusoren, Krümmern, Stufen und Ventilen, bei dem liegt das Standard-Turbulenzmodell jedes Mal ähnlich daneben. Messungen oder eine hochaufgelöste Simulation sagen der Inversion, wie. Jeder neue Entwurf dieser Art läuft dann mit dem korrigierten Modell.
      - key: Entwurfsstudien vorbereiten
        text: Eine ganze Parameterstudie wird als ein Datensatz exportiert. Ein darauf trainiertes Surrogat kann die Varianten einer Produktfamilie in Sekunden ordnen, während FoehnCraft der Schiedsrichter bleibt, der die endgültigen Zahlen rechnet.
      - key: Anfangen, bevor es die Adjungierte gibt
        text: Die Inversion braucht keine Gradienten, nur Läufe des Lösers. Sie arbeitet mit dem Löser, wie er heute ist, während die Adjungierte noch gebaut wird.
    note: "Die Grenzen, offen gesagt: Eine Korrektur hilft innerhalb der Strömungsklasse, an die sie angepasst wurde, und es muss geprüft werden, dass sie anderswo nichts verschlechtert (zum Beispiel an der ebenen Platte). Wo die Form des Turbulenzmodells selbst falsch ist, etwa bei starken Sekundärströmungen, hilft sie nicht. Ein Surrogat ordnet Varianten, den endgültigen Lauf ersetzt es nicht."
  caption_link: Galerie 388d
  caption_href: foehncraft/gallery/turbulence/#field-inversion
  cells:
    - key: Der Löser als Python-Objekt
      text: n Schritte vorwärts, Felder als NumPy-Arrays lesen und setzen, Schnappschüsse machen. Wer von einem wiederhergestellten Schnappschuss weiterrechnet, bekommt Bit für Bit dasselbe Ergebnis. Das ist die Grundlage, um Surrogate gegen den Löser zu trainieren, für Warmstarts und Regelkreise. Das Muster folgt Wei, Li & Thuerey, Solver-as-Teacher (NeurIPS 2026).
      link: Galerie 388a
      href: foehncraft/gallery/python/#solver-as-teacher
    - key: Korrekturfelder
      text: Ein Faktor β auf die Produktion von k und ein Quellterm je Gleichung. Jedes lässt sich als Ausdruck, Felddatei oder Array angeben. Mit β = 1 ist das Ergebnis bitgleich zum Modell ohne Korrekturen. Die Form folgt dem indirekten Korrektor von Wei, Franz, List & Thuerey (2025).
      link: Galerie 388b
      href: foehncraft/gallery/turbulence/#correction-fields
    - key: Trainingsdaten gleich mit
      text: Jeder Lauf wird als HDF5-Probe exportiert, mit den Feldern, dem Netz als Graph für Graph-Netze und seiner Herkunft. Eine ganze Parameterstudie wird ein Datensatz mit einer Parquet-Tabelle.
      link: Galerie 388c
      href: foehncraft/gallery/python/#dataset-export
    - key: Agents inklusive
      text: Jeder Schritt ist ein Werkzeug, das ein KI-Assistent über MCP aufrufen kann.
  plain2:
    title: Einfach erklärt
    steps:
      - "Der Löser ist wie ein Taschenrechner, der jedes Mal dieselbe Antwort gibt. Hier lässt er sich auch aus Python steuern: Strömung setzen, ein paar Schritte rechnen, das Ergebnis ansehen, zurückgehen und neu versuchen."
      - "Ein gelerntes Modell (ein Surrogat) kann eine Strömung blitzschnell schätzen, kann aber danebenliegen. Also gibt es seine Schätzung als Startpunkt an den Löser, und der Löser rechnet sie fertig."
      - "Der Unterschied zwischen der Schätzung und der Antwort des Lösers ist genau das, woraus das Modell lernt. Der Löser ist der Lehrer."
      - "Korrekturen an einem Turbulenzmodell sind einfache Felder, wie eine Landkarte. Der Löser liest sie als Eingabe. Jeder Lauf wird mit Feldern und Einstellungen gespeichert, sodass eine ganze Studie zu einem Datensatz wird."
    why_title: Warum so
    why:
      - "Die Antwort kommt immer vom Löser, also lässt sie sich prüfen und wiederholen."
      - "Ein gelerntes Modell kann nur beschleunigen oder eine Eingabe verbessern. Die Physik ersetzt es nie."
      - "Ein KI-Assistent kann jeden dieser Schritte über MCP ausführen, denn jeder ist ein Werkzeug."
    note: "Das Solver-as-Teacher-Beispiel (Galerie 388a) läuft in etwa 4 Sekunden und braucht kein Netzwerk."
roadmap:
  title: "Als Nächstes: Optimieren"
  lead: "Das Lernen aus Daten ist drin. Als Nächstes soll der Assistent ein besseres Design finden: Gradienten aus der Adjungierten, dann Topologieoptimierung. Beides ist nicht fertig, und der Stand jeder Linie wird offen gesagt."
  entries:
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
