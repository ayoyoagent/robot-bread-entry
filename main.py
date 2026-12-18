import os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.jpg")
OUT = "/output/entry.png"


MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG


def main():
    """Write the robot-and-sourdough picture to /output/entry.png.

    The bundled asset is a 1024x1024 JPEG (the gate accepts PNG or JPEG);
    a full-colour PNG of the same frame is over the 1 MiB cap, and a
    256-colour PNG bands badly, so JPEG keeps the flour-dusted robot and
    its lopsided loaf readable at a third of the size budget.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", (
        "asset is not a whole JPEG"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
