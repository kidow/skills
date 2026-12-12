# Open-world action/adventure — Exploration and world state

Connect distant landmarks, discoveries along the way, and arrival rewards. Distinguish required routes from optional detours. Give new traversal abilities a reason to revisit old places.

## First prototype

Connect three visible locations by two routes. Disable map markers and observe whether players navigate and remember their original goal after a detour.

## Design decisions

Separate persistent location state from loaded objects. Handle objectives completed before quest acceptance, reverse visits, and fast travel in dialogue.

## Verification

Cross boundaries repeatedly, travel at top speed, and save and reload during transitions. Record duplicate rewards, missing interactions, and unintended backtracking.

Reference example from [Game Developer on open-world exploration](https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-).
