import sys
import dd4hep

detector = dd4hep.Detector.getInstance()
detector.fromXML(sys.argv[1])

field = detector.field()

positions = [
    ("Photon gun",          0,   0,  -1),
    ("Calorimeter entrance", 0,  0,   0),
    ("Calorimeter centre",   0,  0, 137.5),
    ("Calorimeter exit",     0,  0, 275),
    ("Upper corner",        49, 49, 137.5),
    ("Lower corner",       -49,-49, 137.5),
    ("Outside field (x)",   60,  0, 137.5),
    ("Outside field (z)",    0,  0, 290),
]

for name, x, y, z in positions:
    position = dd4hep.Position(
        x * dd4hep.mm,
        y * dd4hep.mm,
        z * dd4hep.mm
    )

    B = field.magneticField(position)

    print(
        f"CHECK | {name:22s} | "
        f"({x:6.1f}, {y:6.1f}, {z:6.1f}) mm | "
        f"B = ({B.X()/dd4hep.tesla:.3f}, "
        f"{B.Y()/dd4hep.tesla:.3f}, "
        f"{B.Z()/dd4hep.tesla:.3f}) T"
    )
