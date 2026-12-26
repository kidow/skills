# Sight, cover and light

Compare [2D visibility](https://www.redblobgames.com/articles/visibility/) for continuous walls with [grid line drawing](https://www.redblobgames.com/grids/line-drawing/) for cell blockers. Define eye position, range, facing, target samples and whether touching a corner blocks sight. Choose supercover when every touched cell matters.

Keep rendering, detection, projectile collision and explosion cover rules explicit. Share blockers when rules agree. Explain intentional differences such as transparent cover to the player. Use engine queries as a baseline before custom sweeps.

Capture the same positions on either side of a corner, while a door opens and with a moving occluder. Compare actual AI detection with the overlay frame by frame. Test collinear walls, shared endpoints, targets on range boundaries and reciprocal sight when required. Profile many observers with moving obstacles.
