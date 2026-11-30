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
agents:
  title: Made for assistants
  lead: Every tool of the family is also a tool for an AI assistant. FoehnCraft, KoflCraft and MurmelCraft each run an MCP server that offers exactly the actions of the command line and the window, nothing hidden and nothing extra. Ask in plain language; the assistant meshes, runs, looks and reports, with the limitations of every result up front.
  cells:
    - key: foehn mcp
      color: var(--craft-falcon)
      text: Check a case, see what a run will cost, start it under limits you set, watch and steer it, read the summary. Every call is journaled and replays without a window.
    - key: kofl mcp
      color: var(--craft-stag)
      text: Mesh an STL or a block topology, check the quality, set size sources and patches. Every answer carries its evidence and its limitations.
    - key: murmel mcp
      color: var(--craft-marmot)
      text: Open a mesh or a result, cut it, colour it, probe it and answer from the numbers. The same tools the window's buttons call.
  chat:
    you: you
    claude: assistant
    ask: Open the FoehnCraft result of the Manifold and show me how the air moves through the box. Is there a recirculation?
    answer: Yes, two. The bend delivers a jet that crosses the box and reaches the far wall; there it splits and turns back along both sides at about 0.01 m/s, a fifth of the inlet speed.
    note: A recorded chat with MurmelCraft, eleven tool calls, nobody clicked.
  links:
    - label: How agents work here
      href: agents/
    - label: Connect an assistant
      href: foehncraft/agents/
    - label: Chats with MurmelCraft
      href: murmelcraft/chats/
    - label: Chats with KoflCraft
      href: koflcraft/chats/
roadmap:
  title: Learning and optimisation
  lead: The next step after "ask it in a chat" is "let it find a better design". Three lines of work, each with its honest state today.
  entries:
    - key: learned models
      state: planned
      status: planned
      text: Learned closure corrections and surrogates for design sweeps, kept outside the solver. A model enters as a field or a closed-form expression, so runs stay reproducible; FoehnCraft makes the data and judges the result.
      link: the assessment
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step20-data-driven-models.md
    - key: adjoint
      state: started
      status: first stage on main
      text: The discrete adjoint gives the gradient of a flow or heat transfer result with respect to many design parameters at the price of one more run. The residual as one callable and the reverse sweep of the momentum kernel are in and checked against finite differences; the solve follows.
      link: the plan
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step27-adjoint-solver.md
    - key: topology optimisation
      state: planned
      status: planned
      text: Where should material be at all? A Brinkman density field on a fixed mesh, driven by the adjoint's gradients, as the first stage of design optimisation. Penalised immersed bodies are on main already.
      link: the strategy
      href: https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step26-design-optimization.md
---
