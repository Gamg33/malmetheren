"""Minimal big-endian NBT writer/reader (enough for vanilla structure templates)."""
import gzip
import struct

END, BYTE, SHORT, INT, LONG, FLOAT, DOUBLE, BYTE_ARRAY, STRING, LIST, COMPOUND, INT_ARRAY, LONG_ARRAY = range(13)


class Int(int):
    pass


class Byte(int):
    pass


class TypedList(list):
    """A list with an explicit element tag type (needed for empty lists)."""

    def __init__(self, tag, items=()):
        super().__init__(items)
        self.tag = tag


def _tag_of(v):
    if isinstance(v, Byte):
        return BYTE
    if isinstance(v, bool):
        return BYTE
    if isinstance(v, int):
        return INT
    if isinstance(v, float):
        return DOUBLE
    if isinstance(v, str):
        return STRING
    if isinstance(v, dict):
        return COMPOUND
    if isinstance(v, (list, tuple)):
        return LIST
    raise TypeError(f"unsupported NBT value {v!r}")


def _str(s):
    b = s.encode("utf-8")
    return struct.pack(">H", len(b)) + b


def _payload(tag, v):
    if tag == BYTE:
        return struct.pack(">b", int(v))
    if tag == INT:
        return struct.pack(">i", v)
    if tag == FLOAT:
        return struct.pack(">f", v)
    if tag == DOUBLE:
        return struct.pack(">d", v)
    if tag == STRING:
        return _str(v)
    if tag == COMPOUND:
        out = bytearray()
        for k, x in v.items():
            t = _tag_of(x)
            out += bytes([t]) + _str(k) + _payload(t, x)
        out.append(END)
        return bytes(out)
    if tag == LIST:
        if isinstance(v, TypedList):
            et = v.tag
        elif len(v) == 0:
            et = END
        else:
            et = _tag_of(v[0])
        return bytes([et]) + struct.pack(">i", len(v)) + b"".join(_payload(et, x) for x in v)
    raise TypeError(tag)


def dumps(root, name=""):
    return bytes([COMPOUND]) + _str(name) + _payload(COMPOUND, root)


def write_gzip(path, root):
    with open(path, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as f:
        f.write(dumps(root))  # mtime=0 and no filename -> reproducible bytes


# --- reader (used by tests / round-trip checks) ---
def _read(buf, i, tag):
    if tag == BYTE:
        return struct.unpack_from(">b", buf, i)[0], i + 1
    if tag == SHORT:
        return struct.unpack_from(">h", buf, i)[0], i + 2
    if tag == INT:
        return struct.unpack_from(">i", buf, i)[0], i + 4
    if tag == LONG:
        return struct.unpack_from(">q", buf, i)[0], i + 8
    if tag == FLOAT:
        return struct.unpack_from(">f", buf, i)[0], i + 4
    if tag == DOUBLE:
        return struct.unpack_from(">d", buf, i)[0], i + 8
    if tag == STRING:
        n = struct.unpack_from(">H", buf, i)[0]
        return buf[i + 2:i + 2 + n].decode("utf-8"), i + 2 + n
    if tag == LIST:
        et = buf[i]
        n = struct.unpack_from(">i", buf, i + 1)[0]
        i += 5
        out = []
        for _ in range(n):
            x, i = _read(buf, i, et)
            out.append(x)
        return out, i
    if tag == COMPOUND:
        out = {}
        while True:
            t = buf[i]
            i += 1
            if t == END:
                return out, i
            k, i = _read(buf, i, STRING)
            out[k], i = _read(buf, i, t)
    if tag in (BYTE_ARRAY, INT_ARRAY, LONG_ARRAY):
        n = struct.unpack_from(">i", buf, i)[0]
        size = {BYTE_ARRAY: 1, INT_ARRAY: 4, LONG_ARRAY: 8}[tag]
        return None, i + 4 + n * size
    raise ValueError(tag)


def read_gzip(path):
    with gzip.open(path, "rb") as f:
        buf = f.read()
    assert buf[0] == COMPOUND
    _, i = _read(buf, 1, STRING)
    root, _ = _read(buf, i, COMPOUND)
    return root
