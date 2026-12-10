import struct

FORMAT = "<Hi4s"
SIZE = struct.calcsize(FORMAT)


def pack_reading(sensor, value, unit):
    return struct.pack(FORMAT, sensor, value, unit.encode("ascii"))


def unpack_readings(data):
    if len(data) % SIZE:
        raise ValueError("bad length")
    return [(s, v, u.rstrip(b"\0").decode("ascii")) for s, v, u in struct.iter_unpack(FORMAT, data)]
