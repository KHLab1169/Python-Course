import struct

FORMAT = "Hi4s"
SIZE = struct.calcsize(FORMAT)


def pack_reading(sensor, value, unit):
    raw = unit.encode("ascii")
    if len(raw) > 4:
        raise ValueError("unit is at most 4 characters")
    return struct.pack(FORMAT, sensor, value, raw)


def unpack_readings(data):
    if len(data) % SIZE:
        raise ValueError("bad length")
    return [(s, v, u.rstrip(b"\0").decode("ascii")) for s, v, u in struct.iter_unpack(FORMAT, data)]
