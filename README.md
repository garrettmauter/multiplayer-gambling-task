# Multiplayer Gambling Task

A real-time multiplayer behavioral experiment built in oTree, designed to study the cognitive mechanism driving social conformity. Three participants play simultaneously, making choices between slot machines while observing each other's decisions and outcomes.

## What it does

- Participants choose between two options on each trial
- After all three players choose, they see what others picked and whether the group reached consensus
- Reward feedback is shown, with outcomes depending on both individual choices and social alignment
- Probe trials test learned preferences between conditions

## Technical highlights

- **Real-time multiplayer**: Uses oTree's `WaitPage` and `group_by_arrival_time` for live 3-player sessions
- **Precise timing**: Captures stimulus onset, response time, and phase durations for fMRI synchronization
- **Counterbalanced design**: Trial sequences ensure balanced exposure to all stimulus/condition combinations
- **Prolific/Heroku ready**: Deployed for online data collection with 350+ participants

## Running locally
```bash
pip install otree
otree devserver
```

Then open http://localhost:8000.

## Citation

Mauter & Liljeholm (2026). *Reward & Imitation in Social Conformity*. bioRxiv. https://doi.org/10.64898/2026.01.15.699770
