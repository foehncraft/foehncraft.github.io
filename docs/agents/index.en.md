# Agents

FoehnCraft, KoflCraft and MurmelCraft are built to be driven by an AI assistant as much as by a person. Every action of the command line and of the window is a registered *tool*, and each program serves its tools over the [Model Context Protocol](https://modelcontextprotocol.io/) (MCP). There is no second, smaller set of actions for agents: what a person can do, an assistant can do, and the other way round.

> *"Open the FoehnCraft result of the Manifold and show me how the air moves through the box. Is there a recirculation?"*
>
> The assistant opened the result, cut it through the middle, coloured it by speed, put arrows on the cut, probed two points and answered with the numbers. Eleven tool calls, the same ones the window's buttons make; nobody clicked. ([the chat](../murmelcraft/chats.md#2-where-does-the-air-go))

## One server per tool

| Program | Start it with | The assistant can | Guide |
|---|---|---|---|
| FoehnCraft | `foehn mcp` | check a case, see what a run will cost, start it under limits you set, watch and steer it, read the summary and the histories | [Connect an assistant](../foehncraft/agents.md) |
| KoflCraft | `kofl mcp` | mesh an STL or a block topology, check the quality, set size sources and patches, export for the solver | [MCP set-up](../koflcraft/m1-usage.md#mcp) |
| MurmelCraft | `murmel mcp` | open a mesh or a result, cut, colour, probe and measure it, save pictures and movies | [The MCP server](../murmelcraft/mcp.md) |

The three servers are independent and share file formats, so one assistant can mesh with KoflCraft, solve with FoehnCraft and look at the result with MurmelCraft.

## What stays in your hands

An assistant is a guest in a project folder, not the owner of your computer.

- **Folders.** A server starts with the folders it may read and the folders it may write. Nothing outside them is touched.
- **An action table per project.** For each kind of action (start a run, exceed the cost estimate, overwrite results, write outside the roots) you say whether it runs, asks you first or is refused. A host that cannot ask refuses.
- **Limits are required.** A run needs its limits, so a runaway case cannot be started by a sloppy question.
- **Evidence and limitations first.** Every answer carries what it is based on and what it does not cover. A partial result is never presented as success.
- **A journal.** Every call is recorded with its typed input and can be replayed without a window, by you, later (`foehn run --script`).

## Connect one

Three steps, in full in the [guide](../foehncraft/agents.md):

1. Give the assistant a project folder of its own, with copies of the cases it should work on and an empty folder for its runs.
2. Register the server with your assistant, for example:

    ```
    claude mcp add foehn -- /path/to/foehn mcp \
        --read-root ~/cfd/heatsink --write-root ~/cfd/heatsink/runs
    ```

3. Ask in plain language.

## Chats and studies to read

- [An assistant sizes a spray cooler from one question](../foehncraft/gallery/runs.md#spray-cooler-chat): it writes the case, runs it three times and answers with the water flow, the outlet temperature and the limitations.
- [An assistant runs a study of four fin pitches](../foehncraft/gallery/runs.md#heat-sink-study) under run limits and a budget, with the refused calls, and a journal you replay.
- [Four chats with MurmelCraft](../murmelcraft/chats.md): is my mesh good enough, where does the air go, what is the pressure drop, show me the blocks.
- [Four chats with KoflCraft](../koflcraft/chats.md): a pipe with a baffle for FoehnCraft, a NACA 2412 C-grid, the Manifold with hexahedra, a furnace with a limit and an approval.

## Learn from data, without AI inside the solver

Learned models and measurements can improve a simulation while the solver stays exact, reproducible and inspectable. Models enter only as fields, never as code running inside the solver.

- **Fix a turbulence model from measurements.** An ensemble Kalman inversion finds a correction field for k-ω SST on the backward-facing step from the Driver & Seegmiller data, with no adjoint: the error in reattachment halves (8 % to 4 %) in about 15 lines of Python ([gallery 388d](../foehncraft/gallery/turbulence.md#field-inversion)).
- **The solver as a Python object.** Advance n steps, read and set fields as NumPy arrays, take snapshots; restoring one gives the same result bit for bit ([gallery 388a](../foehncraft/gallery/python.md#solver-as-teacher)).
- **Correction fields.** A factor β on the production of k and a source term per equation, as an expression, a field file or an array. With β = 1 the result is bit-identical to the model without corrections ([gallery 388b](../foehncraft/gallery/turbulence.md#correction-fields)).
- **Training data out of the box.** Each run is an HDF5 sample with the fields, the mesh as a graph and its provenance; a parameter study becomes one dataset with a Parquet table ([gallery 388c](../foehncraft/gallery/python.md#dataset-export)).
- **Agents included.** Every step is a tool the assistant can call.

All of it is in the [example gallery](../foehncraft/gallery.md).

## What comes next

Next is letting the assistant find a better design. These lines of work are not finished, and the state of each is said plainly:

| Line | State today |
|---|---|
| Adjoint gradients of flow and heat transfer | first stage on `main`; the solve follows. [The plan](https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step27-adjoint-solver.md) |
| Topology optimisation | planned, on a Brinkman density field driven by the adjoint. [The strategy](https://github.com/chiefenne/Foehncraft/blob/main/docs/requirements/step26-design-optimization.md) |
