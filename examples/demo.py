from emos_game.scenarios import WorldScript
world=WorldScript(seed=42,days=100,order_intensity=1.0)
assert world.digest==WorldScript(seed=42,days=100,order_intensity=1.0).digest
print("World digest:",world.digest)
print("Synthetic actions:",sum(len(world.actions_on(d)) for d in range(1,101)))
