# Practice: Pack data the way C lays it out

When Python talks to C code (with ctypes, or through a file or network format written in C), the data must have exactly the layout the C side expects. The struct module converts between Python values and such bytes.

A C program stores readings as

    struct reading { uint16_t sensor; int32_t value; char unit[4]; };

packed with no padding, little-endian: 2 + 4 + 4 = 10 bytes.

Specification:
- pack_reading(sensor, value, unit) returns those 10 bytes. unit is text of at most 4 ASCII characters, padded with zero bytes; a longer unit raises ValueError.
- unpack_readings(data) takes any number of such records back to back and returns a list of (sensor, value, unit) tuples, with the padding removed from unit. If the length is not a multiple of 10, raise ValueError.

Example: pack_reading(7, -40, "C") returns b"\x07\x00\xd8\xff\xff\xffC\x00\x00\x00".

## Hints

- The format "<Hi4s" means: little-endian with no padding (<), unsigned 16-bit (H), signed 32-bit (i), 4 raw bytes (4s).
- struct.pack pads a 4s field with zero bytes but silently cuts a longer one, so check the length yourself first.
- struct.iter_unpack(FORMAT, data) walks records back to back; strip the zero bytes with rstrip(b"\0") before decoding.

## Explanation

Without the < prefix struct uses the computer's native layout, which adds 2 bytes of padding after the uint16 so the int32 starts on a 4-byte boundary, just as a C compiler would: 12 bytes instead of 10, and the C side reads garbage. Declaring byte order and packing explicitly is what file formats and network protocols do, and it is the same knowledge you need for ctypes.Structure (_pack_ = 1) when a C library expects a packed struct.
