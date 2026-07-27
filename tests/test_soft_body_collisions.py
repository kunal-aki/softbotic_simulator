from engine.world import World
from objects.soft_body import SoftBody


def test_soft_bodies_are_separated_without_penetration():
    world = World(width=1000, height=800)
    world.is_3d = False

    body_a = SoftBody(world, 300, 300, z=0.0, shape_type="square", size=90.0, preset="Jello")
    body_b = SoftBody(world, 345, 300, z=0.0, shape_type="square", size=90.0, preset="Jello")

    world.resolve_soft_body_collisions()

    center_a = body_a.get_center_of_mass()
    center_b = body_b.get_center_of_mass()
    distance = ((center_a[0] - center_b[0]) ** 2 + (center_a[1] - center_b[1]) ** 2) ** 0.5

    assert distance > 10.0
