---
template: home.html
title: FoehnCraft · open-source CFD
hide:
  - navigation
  - toc
  - footer
hero:
  image: hero/spray-g-t0400.jpg
  alt: The plumes of the ECN Spray G injector at 0.4 ms, drops as spheres sized by diameter and coloured by speed
  credit: ECN Spray G · t = 0.400 ms
  kicker: v1.4.0 · rust · gpu · mit
  title: Industry-strength CFD.
  title_muted: Open source.
  lead: A general purpose CFD solver written in Rust and built for modern GPUs, verified case by case against published data.
  primary:
    label: Get started
    href: foehncraft/
  secondary:
    label: Verification status
    href: https://github.com/chiefenne/Foehncraft/blob/main/docs/verification/status.md
install:
  comment: install with Kraxn, then check
  text: One installer for macOS, Windows and Linux. No Rust, no Python, no package manager needed.
  link: Get Kraxn
toolchain:
  title: The toolchain
  tools:
    - name: FoehnCraft
      logo: foehncraft.png
      text: The solver. Flow, heat, sprays, reacting flow and radiation on CPUs and NVIDIA GPUs.
      label: The falcon
      color: var(--craft-falcon)
      href: foehncraft/
    - name: KoflCraft
      logo: koflcraft.png
      text: The mesher. Polyhedral meshes for CFD and multi-physics simulations.
      label: The stag
      color: var(--craft-stag)
      href: koflcraft/
    - name: MurmelCraft
      logo: murmelcraft.png
      text: The viewer. Meshes and results on the desktop, the command line and over MCP.
      label: The marmot
      color: var(--craft-marmot)
      href: murmelcraft/
    - name: Kraxn
      logo: kraxn.png
      text: "The installer. Tyrolean for the carrying frame on your back: it carries the three up the hill."
      label: The frame
      color: var(--craft-frame)
      href: kraxn/
capabilities:
  title: What works today
  cells:
    - key: flow
      text: Incompressible and low-Mach, laminar and RANS
    - key: heat
      text: Energy equation, conjugate heat transfer, buoyancy
    - key: machines
      text: Rotating machinery and deforming meshes
    - key: multiphysics
      text: Lagrangian sprays, species, reacting flows
    - key: radiation
      text: Monte Carlo radiation, water and steam circuits
    - key: hardware
      text: CPUs, NVIDIA GPUs and several MPI ranks
gallery:
  title: Gallery
  link: all cases
  href: https://github.com/chiefenne/Foehncraft/blob/main/docs/gallery.md
  pictures:
    - image: foehncraft.jpg
      alt: Streamlines through a shell-and-tube heat exchanger with baffles, coloured by air speed
      label: FoehnCraft · solve
      color: var(--craft-falcon)
      caption: Air through a baffled heat exchanger, coloured by speed
    - image: koflcraft.jpg
      alt: "Cut through a polyhedral mesh around pipes: green clipped Voronoi cells with thin prism layers along the orange pipe walls"
      label: KoflCraft · mesh
      color: var(--craft-stag)
      caption: Prism layers on a clipped Voronoi mesh
    - image: murmelcraft.jpg
      alt: MurmelCraft showing a cut through the FoehnCraft result of a heat exchanger shell, coloured by velocity, with arrows marking the flow
      label: MurmelCraft · view
      color: var(--craft-marmot)
      caption: A result of the solver, cut and coloured by velocity
    - image: kraxn.jpg
      alt: The Kraxn installer window offering MurmelCraft, KoflCraft and FoehnCraft
      label: Kraxn · install
      color: var(--craft-frame)
      caption: One window installs the whole family
---
