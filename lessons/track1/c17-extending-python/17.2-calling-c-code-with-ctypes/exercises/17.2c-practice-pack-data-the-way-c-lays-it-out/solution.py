import struct

FORMAT = "<Hi4s"  # little-endian, no padding: uint16, int32, 4 bytes
SIZE = struct.calcsize(FORMAT)


def pack_reading(sensor, value, unit):
    raw = unit.encode("ascii")
    if len(raw) > 4:
        raise ValueError("unit is at most 4 characters")
    return struct.pack(FORMAT, sensor, value, raw)  # 4s pads with zero bytes


def unpack_readings(data):
    if len(data) % SIZE:
        raise ValueError(f"length must be a multiple of {SIZE}")
    return [
        (sensor, value, unit.rstrip(b"\0").decode("ascii"))
        for sensor, value, unit in struct.iter_unpack(FORMAT, data)
    ]
