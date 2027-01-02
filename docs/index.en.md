---
template: home.html
title: FoehnCraft · open-source CFD
hide:
  - navigation
  - toc
  - footer
hero:
  image: hero/container.jpg
  video: hero/container.mp4
  alt: Rendered video of a steel container cut open – a hydrogen flame grows past four stacks of cargo, turns into a detonation, and a relief plate on four coil springs lifts off the roof
  credit: hydrogen in a loaded container · a demonstration, not a validated blast
  kicker: v1.4.0 · rust · gpu · mit
  title: Industry-strength CFD.
  title_muted: Open source.
  lead: A general purpose CFD solver written in Rust and built for modern GPUs, verified case by case against published data.
  primary:
    label: Quick start
    href: murmelcraft/quickstart/
  secondary:
    label: Verification status
    href: https://github.com/chiefenne/Foehncraft/blob/main/docs/verification/status.md
demo:
  image: hero/three-rotors-end.jpg
  start: hero/three-rotors-start.jpg
  video: hero/three-rotors
  alt: Vorticity in a vessel with three stirrers that start from rest, three straight blades at +10 rad/s, seven curved blades at +20 rad/s and five straight blades turning the other way at −15 rad/s
  credit: three rotors · sliding mesh · vorticity z
  kicker: foehn mcp
  title: From one sentence to moving rotors
  lead: One sentence in a chat with an AI assistant connected to foehn mcp. The assistant wrote the mesh script and the case, checked the mesh, ran three sliding rotors and rendered the vorticity. Runs wait for your approval in the chat.
  chat:
    you: you
    prompt: Make a 2D domain with three rotors (3, 5, 7 blades), each rotating with different speed, one turns in opposite direction and make an animation of the vorticity
    steps:
      - key: mesh
        text: Gmsh script written, 26 060 cells
      - key: check
        text: foehn checks the mesh, quality ok
      - key: approve
        text: you approve the run
      - key: run
        text: 800 steps on 4 CPU cores, about 10 min
      - key: render
        text: vorticity animated with ParaView
    note: A real chat with foehn mcp, replayed. No GUI, no meshing by hand, no case file typed.
    link: gallery 225
    href: foehncraft/gallery/flow/#curved-blades
showcases:
  - image: hero/heat-pipe.jpg
    alt: Cutaway of a flattened copper heat pipe above two chips and a fin stack. One half shows the wick surface, red where water evaporates over the chips and blue where the vapour condenses over the fins. The other half shows the liquid pressure in the wick with arrows of the liquid flowing back to the chips. Stream lines of the vapour run from the chips to the cold end
    credit: flattened heat pipe · copper, water · two-layer wick · section drawn 4× against the length
    kicker: phase change · porous wick · conjugate heat transfer
    title: Inside a laptop heat pipe
    lead: Two chips heat a closed copper pipe 2.5 mm thick. Water evaporates from the wick, the vapour rushes to the cold end, condenses, and the wick pulls the liquid back. One run solves the wall, both wick layers, the vapour and the phase change between them. The operating temperature and pressure are results, not inputs.
    facts:
      - value: 40 W
        text: from a CPU and a GPU, more than 99.9 % carried as latent heat
      - value: 25 m/s
        text: vapour speed in a core 1.1 mm high
      - value: 22 %
        text: of the capillary limit used by the pressure drops of liquid and vapour
  - image: hero/particle-film.jpg
    video: hero/particle-film.mp4
    alt: Rendered film in four scenes. Three gear shafts in a cut-open gearbox throw golden oil up to the top shaft. Honey runs out of four nozzles into four glass jars, one after the other. A print head lays a new layer of turquoise plastic on the spiral wall of a fan housing. Three lines of grey thermal paste on a chip are pressed into one flat pad under a clear plate
    credit: liquids computed, scenery drawn · slow motion · a demonstration, not compared with measurements
    kicker: particles without a mesh · free surfaces · moving walls · thick liquids
    title: Four liquids, no mesh
    lead: Gear oil thrown up by three shafts, honey into four jars, a printed layer on a fan housing, thermal paste under a plate. The liquid is made of particles that splash, pour, stick and spread, and meet walls that turn, press or stand still. Thin oil and stiff paste run in the same solver.
    facts:
      - value: 205 210
        text: particles of oil in the gearbox, 1.25 mm each
      - value: 3 flow laws
        text: constant viscosity for oil and honey, shear-thinning plastic, paste with a yield stress
      - value: "0"
        text: particles lost in the four runs
  - image: hero/spray-g.jpg
    alt: The eight plumes of a gasoline injector in 3D, cut open along the plane of two plumes. Drops are spheres coloured by their diameter, large blobs at the nozzle breaking up into a cloud of small drops with larger drops at the plume heads. Behind them the plane shows the fuel vapour on one side and the gas cooled by evaporation on the other
    credit: ECN Spray G · iso-octane, 8 holes · 0.4 ms after the start of injection · drops drawn larger than true
    kicker: sprays · breakup · evaporation · two-way coupling
    title: Eight plumes of a gasoline injector
    lead: Iso-octane leaves eight holes at 200 bar into nitrogen at 300 °C. The liquid strips into blobs, the blobs break into drops, the drops collide and evaporate, and the vapour cools the gas around the plumes. One run of the Engine Combustion Network's Spray G, against its measured penetration.
    facts:
      - value: 24.2 mm
        text: liquid penetration at 0.4 ms, measured 23.8 mm
      - value: 11 million
        text: drops in the eight plumes, Sauter mean diameter 10 µm
      - value: 141 °C
        text: coldest gas, cooled from 300 °C by evaporation
  - image: hero/heat-exchanger.jpg
    alt: Stepped cutaway of a shell and tube heat exchanger on a dark background. In the front half the housing, tubes and the air inlet nozzle are cut on the mid plane and show the air temperature, 300 °C yellow in the inlet nozzle and cooler between the tubes, the water in the tubes near 20 °C in blue and the steel in grey. In the rear half stream lines of the air, coloured by temperature, wind round the baffles to the outlet at about 125 °C
    credit: shell and tube exchanger · air, water, carbon steel · 478 000 cells · one steady conjugate run
    kicker: conjugate heat transfer · two fluids · steel
    title: Hot air, water and steel in one run
    lead: Hot air enters the shell at 300 °C and winds round three baffles past seven water tubes. The air, the water and every steel part share one mesh, each fluid with its own material and its own operating pressure. The heat the air gives up, the heat lost through the housing and the heat the water takes up come out of the same run.
    facts:
      - value: 1.72 kW
        text: given up by the air, cooled from 300 °C to 124 °C
      - value: "0.63"
        text: effectiveness of the air side
      - value: 6 zones
        text: of air, water and steel in one mesh, the interfaces found by the solver
  - image: hero/sugar-dryer-cooler.jpg
    alt: Cutaway of a fluid bed dryer-cooler for sugar 1.6 m long, 45 s after wet crystals were put in. Below the bed, red arrows bring hot air at 80 °C into the dryer chamber and blue arrows cool air at 20 °C into the cooler chamber. The near half of the dryer bed is coloured by the moisture of the crystals, dry below the drying front and wet above it, with enlarged crystals on its surface; the far half shows the sugar temperature, about 50 °C at the top and cold at the bottom of the cooler. Stream lines of the moist air rise from the bed into the two hoods and their exhausts
    credit: fluid bed dryer-cooler · sugar crystals, humid air · 56 880 cells · 45 s after the start · demonstration
    kicker: porous bed · moisture · two temperatures
    title: Drying sugar in a fluid bed
    lead: Sugar leaves the centrifuges with a film of syrup on every crystal, about 1 % water. Hot air at 80 °C dries it in the first part of the machine, cool air at 20 °C cools it in the second. One run solves the air and the bed of crystals, each with its own temperature, and shows where the water goes and where the heat for it comes from in the first minute.
    facts:
      - value: 0.50 %
        text: mean moisture after 45 s, from 1 % at the start; the drying front is half way up the bed
      - value: 82 %
        text: relative humidity of the air leaving the bed at about 50 °C
      - value: 23 min
        text: for the first minute of the batch on four CPU cores
  - image: hero/tube-boiling.jpg
    alt: Illustration of a heated tube as a glass tube rising to the right, water entering through a grey pipe at the lower left and steam and water leaving at the upper right. The liquid speed on the plane through the axis grows from 1 to 4 m/s, six sections across show the liquid temperature from 193 °C at the inlet to saturation at 284 °C, white steam bubbles appear at the wall after a quarter of the length and fill the upper end of the tube. Blue stream tubes of the water and golden arrows run along the tube, red arrows mark the heat into the wall
    credit: Bartolomei et al. B-7 · water, 6.8 MPa · radius drawn 20×, bubbles 14× · bubbles drawn where the run has steam
    kicker: two-fluid model · wall boiling · IAPWS-IF97
    title: Water boiling in a heated tube
    lead: Water at 6.8 MPa rises through a 12 mm tube heated over 1.5 m. It starts to boil at the wall while the core is still far below saturation, and the steam spreads to the axis towards the outlet. A two-fluid model with wall boiling after Kurul and Podowski and steam from IAPWS-IF97, against the measured void of Bartolomei et al. (1982).
    facts:
      - value: 1.13 MW/m²
        text: heat flux into the wall
      - value: 69 %
        text: steam by volume at the outlet, water in at 193 °C
      - value: −0.129
        text: equilibrium quality at the onset of boiling, measured −0.124
  - image: hero/stirred-tank.jpg
    alt: Cutaway of a baffled stirred tank. A wedge cut towards the viewer shows the turbulent kinetic energy on its left face and the speed on its right face. At the impeller a window shows the three-blade hydrofoil coloured by pressure, the tip vortex of each blade as an iso-surface of the Q criterion, the sparger ring and the speed in a plane just below the impeller
    credit: stirred tank T = 1 m · water · 607 000 cells · moving reference frame · demonstration
    kicker: rotating machinery · moving reference frame · k-ω SST
    title: Tip vortices in a stirred tank
    lead: A three-blade hydrofoil turns at 90 rpm in a tank of 1 m with three baffles, a sparger ring and a feed pipe. It pumps the water down and out along the dished base; the water climbs along the wall and returns along the shaft. Power and pumping numbers, and where the tank does not mix, come from one run.
    facts:
      - value: "0.30"
        text: power number
      - value: "0.45"
        text: pumping number, downward through the plane below the impeller
      - value: 13 %
        text: of the volume moves slower than 5 % of the tip speed
  - image: hero/furnace.jpg
    alt: Cutaway of a box furnace on a dark background, the near half taken off at the plane of the flame. The plane shows the gas temperature of the flame from the burner disc. Seven cooled tubes under the roof, the floor and the far walls are coloured by the net radiative flux into them. Paths of energy bundles cross the chamber, cyan from the gas and magenta from the walls, fading as the gas absorbs them; the flue gas opening is outlined on the back wall
    credit: box furnace 4 × 2 × 2.5 m · flame prescribed, radiation computed · 8 million bundles in one call
    kicker: radiation · Monte Carlo · participating gas
    title: Radiation in a furnace
    lead: A flame burns in a refractory chamber with seven cooled tubes under the roof. Energy bundles leave the gas and the walls, reflect off the walls and fade as the gas absorbs them. The lines are real bundles of the call, and the colours on the walls and tubes are the net flux it computes.
    facts:
      - value: 712 kW
        text: taken up by the cooled tubes
      - value: 102 kW/m²
        text: into the tubes, against about 35 kW/m² on average into the floor and side walls
      - value: 8 million
        text: energy bundles in one call of the Monte Carlo solver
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
learn:
  title: Learn from data, without putting AI inside the solver
  lead: FoehnCraft lets learned models and measurements improve a simulation, while the solver stays exact, reproducible and inspectable. Models enter only as fields, never as code running inside the solver.
  image: features/inversion-backstep-sst.png
  alt: Backward-facing step, k-omega SST with and without the correction field found by ensemble Kalman inversion from the Driver and Seegmiller data
  caption_title: Fix a turbulence model from measurements, with no adjoint.
  caption: "An ensemble Kalman inversion finds a correction field for k-ω SST on the backward-facing step from the Driver & Seegmiller data. The error in reattachment is halved (from 8 % to 4 %), and the misfit against the measured wall pressure falls by 40 % (C_p 0.98 → 0.58). It is about 15 lines of Python."
  plain:
    title: In plain words
    steps:
      - "A standard turbulence model (SST) gets the flow behind a step a little wrong: the swirling bubble behind the step comes out too long."
      - "We have measurements of the real flow from a wind-tunnel experiment (Driver & Seegmiller)."
      - "The method tries many small variations of a correction, runs each one, compares it with the measurements and keeps what fits better. After six rounds it settles."
      - "The result is a correction map. The solver reads it like any other input file. Nothing learned runs inside the solver."
    read_title: How to read the picture
    read:
      - "Top: the correction map. Red turns the production of turbulence up, blue turns it down. White means no change."
      - "Top, triangles: where the bubble ends. Dot = measured (6.26 step heights), blue = standard model (6.76), red = corrected (6.01)."
      - "Middle: friction and wall pressure along the lower wall. The red line is closer to the black measured dots than the blue one."
      - "Bottom: velocity profiles at four distances behind the step, the same comparison."
    note: The field belongs to this flow and these measurements. It shows the method, it is not a new universal turbulence model.
  use:
    title: What is it for?
    cells:
      - key: Calibrate a model for a flow class
        text: If you keep simulating the same kind of flow, such as separated internal flows in diffusers, bends, steps and valves, the standard turbulence model is off in a similar way each time. Measurements, or a high-fidelity simulation, tell the inversion how. Every new design of that kind then runs with the corrected model.
      - key: Prepare design sweeps
        text: A whole parameter study exports as one dataset. A surrogate trained on it can rank the variants of a product family in seconds, while FoehnCraft stays the referee that computes the final numbers.
      - key: Start before the adjoint exists
        text: The inversion needs no gradients, only runs of the solver. It works with the solver as it is today, while the adjoint is still being built.
    note: "The limits, plainly: a correction helps inside the flow class it was fitted to, and it must be checked that it does no harm elsewhere (the flat plate, for example). Where the form of the turbulence model itself is wrong, such as in strong secondary flows, it does not help. A surrogate ranks variants, it does not replace the final run."
  caption_link: gallery 388d
  caption_href: foehncraft/gallery/turbulence/#field-inversion
  cells:
    - key: The solver as a Python object
      text: Advance n steps, read and set fields as NumPy arrays, and take snapshots. Advancing again from a restored snapshot gives the same result bit for bit. This is the basis for training surrogates against the solver, warm starts and control loops. The pattern follows Wei, Li & Thuerey, Solver-as-Teacher (NeurIPS 2026).
      link: gallery 388a
      href: foehncraft/gallery/python/#solver-as-teacher
    - key: Correction fields
      text: A factor β on the production of k, and a source term per equation. Each can be given as an expression, a field file or an array. With β = 1 the result is bit-identical to the model without corrections. The form follows the indirect corrector of Wei, Franz, List & Thuerey (2025).
      link: gallery 388b
      href: foehncraft/gallery/turbulence/#correction-fields
    - key: Training data out of the box
      text: Each run is exported as an HDF5 sample with the fields, the mesh as a graph for graph networks, and its provenance. A whole parameter study becomes one dataset with a Parquet table.
      link: gallery 388c
      href: foehncraft/gallery/python/#dataset-export
    - key: Agents included
      text: Every step is a tool an AI assistant can call through MCP.
  plain2:
    title: In plain words
    steps:
      - "The solver is like a calculator that gives the same answer every time. Here it can also be driven from Python: set the flow, advance a few steps, look at the result, go back and try again."
      - "A learned model (a surrogate) can guess a flow in an instant, but it can be wrong. So it hands its guess to the solver as a starting point, and the solver finishes the job."
      - "The difference between the guess and the solver's answer is exactly what the model learns from. That is the solver acting as the teacher."
      - "Corrections to a turbulence model are plain fields, like a map. The solver reads them as input. Every run is saved with its fields and settings, so that a whole study becomes one dataset."
    why_title: Why this way
    why:
      - "The answer always comes from the solver, so it can be checked and repeated."
      - "A learned model can only speed things up or improve an input. It never replaces the physics."
      - "An AI assistant can do every one of these steps through MCP, because each is a tool."
    note: "The solver-as-teacher example (gallery 388a) runs in about 4 seconds and needs no network."
roadmap:
  title: "Next: optimisation"
  lead: "Learning from data is in. The next step is to let the assistant find a better design: gradients from the adjoint, then topology optimisation. Both are not finished, and the state of each is said plainly."
  entries:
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
