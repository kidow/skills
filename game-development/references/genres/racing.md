# Racing — Handling and timekeeping

Separate acceleration, steering, and braking curves from camera lag. Choose the balance between realistic handling and arcade assistance.

## First prototype

Build a short circuit with a straight, a gradual bend, and a sharp corner. Replay identical inputs to isolate the effects of the driving line and automatic corrections.

## Design decisions

Define checkpoint order, direction, allowed shortcuts, and reset locations. Save track and physics versions with ghost runs.

## Verification

Cross the finish in reverse, skip a section, cross a boundary within one frame at speed, and finish simultaneously. Review split times and repeated departures from the course.

Reference example from [Gran Turismo 7 driving assists](https://www.gran-turismo.com/hk/gt7/manual/drivingoption/03).
