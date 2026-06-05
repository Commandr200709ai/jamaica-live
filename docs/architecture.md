# Architecture Overview

This workspace is designed using a modular, extensible architecture.

## Core structure

- `apps/` — runnable applications and demos.
- `libs/` — shared utilities and domain logic.
- `data/` — datasets, fixtures, and transformation files.
- `docs/` — architecture notes, roadmaps, and documentation.
- `scripts/` — helper scripts for setup, launch, and maintenance.

## Design goals

- Keep each module self-contained and easy to extend.
- Favor simple entrypoints and minimal dependencies.
- Make it easy to add new features without disrupting the core structure.
- Document decisions clearly so new contributors can onboard quickly.

## Starter app

The starter app is a small Python CLI under `apps/assistant` designed to demonstrate a runnable workspace slice. It can be expanded into an AI assistant or tooling service.
