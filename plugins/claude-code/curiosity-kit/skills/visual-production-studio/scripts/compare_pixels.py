"""Compare protected RGB samples in two aligned PNG files.

Usage: python3 scripts/compare_pixels.py BEFORE.png AFTER.png MASK.png

Mask value 0 protects a pixel. Mask value 255 allows it to change.
Exit 0 means unchanged, 1 means changed, 2 means the inputs cannot be compared.
"""
import json
import os
import stat
import struct
import sys
import zlib

ROLES = ("BEFORE", "AFTER", "MASK")
SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_FILE = 512 * 1024 * 1024
MAX_PIXELS = 32_000_000
MAX_PROFILE = 16 * 1024 * 1024

# Payload sizes in bytes. None marks a size worked out while reading.
COLOR_SIZES = {
    b"cHRM": 32, b"cICP": 4, b"cLLI": 8, b"gAMA": 4,
    b"iCCP": None, b"mDCV": 24, b"sBIT": None, b"sRGB": 1,
}
# PNG places these color chunks before any palette.
BEFORE_PALETTE = {b"cHRM", b"gAMA", b"iCCP", b"sBIT", b"sRGB"}
REFUSED = {
    b"tRNS": "transparency is not supported",
    b"acTL": "animation is not supported",
    b"fcTL": "animation is not supported",
    b"fdAT": "animation is not supported",
    b"eXIf": "EXIF data makes orientation ambiguous",
}
TEXT_CHUNKS = {b"tEXt", b"zTXt", b"iTXt"}
ORIENTATION_KEYS = {
    b"orientation", b"raw profile type app1", b"raw profile type exif",
    b"raw profile type xmp", b"xml:com.adobe.xmp",
}


def require(condition, role, problem):
    if not condition:
        raise ValueError(f"{role}: {problem}")


def inflate(parts, limit, role):
    """Decompress one complete zlib stream split across parts, up to limit bytes."""
    stream = zlib.decompressobj()
    parts = iter(parts)
    result = bytearray()
    try:
        for part in parts:
            # The spare byte exposes excess output and lets zlib check its checksum.
            result += stream.decompress(part, limit + 1 - len(result))
            if len(result) > limit or stream.eof:
                break
    except zlib.error:
        raise ValueError(f"{role}: compressed data is damaged") from None
    require(len(result) <= limit, role, "decompressed data is too large")
    require(stream.eof and not stream.unused_data and not any(parts), role,
            "compressed data is incomplete or has extra bytes")
    return result


def color_value(name, body, channels, role):
    if name == b"iCCP":
        label, _, rest = bytes(body).partition(b"\0")
        require(0 < len(label) < 80 and rest[:1] == b"\0", role,
                "color profile is malformed")
        return label + b"\0" + inflate([rest[1:]], MAX_PROFILE, role)
    size = channels if name == b"sBIT" else COLOR_SIZES[name]
    require(len(body) == size, role, "color metadata is malformed")
    return bytes(body)


def parse(data, channels, role):
    """Validate the container and return dimensions, color data and packed pixels."""
    require(isinstance(data, bytes), role, "input must be bytes")
    require(len(data) <= MAX_FILE, role, "file is too large")
    require(data.startswith(SIGNATURE), role, "input is not a PNG")
    view = memoryview(data)
    at = len(SIGNATURE)
    previous = size = None
    color = {}
    packed = []
    started = palette = False

    while previous != b"IEND":
        require(at + 12 <= len(data), role, "PNG is truncated")
        length = int.from_bytes(view[at:at + 4], "big")
        end = at + 8 + length
        require(end + 4 <= len(data), role, "PNG is truncated")
        name = bytes(view[at + 4:at + 8])
        body = view[at + 8:end]
        require(name.isalpha() and name[2:3].isupper(), role,
                "chunk name is invalid")
        require(zlib.crc32(view[at + 4:end])
                == int.from_bytes(view[end:end + 4], "big"),
                role, "chunk checksum does not match")
        require((previous is None) == (name == b"IHDR"), role,
                "IHDR must appear once, first")

        if name == b"IHDR":
            require(length == 13, role, "IHDR is malformed")
            width, height, *layout = struct.unpack(">IIBBBBB", body)
            require(0 < width and 0 < height and width * height <= MAX_PIXELS,
                    role, "dimensions are outside the limits")
            color_type = 2 if channels == 3 else 0
            require(layout == [8, color_type, 0, 0, 0], role,
                    "expected 8-bit noninterlaced "
                    + ("RGB" if channels == 3 else "grayscale"))
            size = width, height
        elif name == b"IDAT":
            require(previous == b"IDAT" or not started, role,
                    "pixel chunks are not consecutive")
            started = True
            packed.append(body)
        elif name == b"IEND":
            require(length == 0 and started and end + 4 == len(data), role,
                    "PNG ending is malformed or has extra bytes")
        elif name in REFUSED:
            raise ValueError(f"{role}: {REFUSED[name]}")
        elif name == b"PLTE":
            require(channels == 3, role, "grayscale must not carry a palette")
            # A truecolor palette only suggests display colors, so it is ignored.
            require(not started and not palette and 0 < length <= 768
                    and length % 3 == 0, role,
                    "palette is malformed, repeated or misplaced")
            palette = True
        elif name in COLOR_SIZES:
            require(not started and name not in color
                    and not (palette and name in BEFORE_PALETTE), role,
                    "color metadata is repeated or misplaced")
            color[name] = color_value(name, body, channels, role)
        else:
            require(name[:1].islower(), role, "critical chunk is not supported")
            if name in TEXT_CHUNKS:
                keyword = bytes(body[:80]).split(b"\0", 1)[0].lower()
                require(keyword not in ORIENTATION_KEYS, role,
                        "embedded metadata makes orientation ambiguous")
        previous = name
        at = end + 4

    require(not (b"iCCP" in color and b"sRGB" in color), role,
            "color metadata conflicts")
    return size, color, packed


def decoded_rows(packed, size, channels, role):
    """Yield rows of original samples after reversing the PNG predictors."""
    width, height = size
    stride = width * channels
    expected = (stride + 1) * height
    raw = inflate(packed, expected, role)
    require(len(raw) == expected, role, "pixel data has the wrong length")

    # Leading zeros stand in for the neighbors beyond the left edge.
    above = bytearray(channels + stride)
    for start in range(0, expected, stride + 1):
        method = raw[start]
        require(method <= 4, role, "row predictor is invalid")
        row = bytearray(channels) + raw[start + 1:start + 1 + stride]
        positions = range(channels, len(row))
        if method == 1:
            for i in positions:
                row[i] = (row[i] + row[i - channels]) & 255
        elif method == 2:
            for i in positions:
                row[i] = (row[i] + above[i]) & 255
        elif method == 3:
            for i in positions:
                row[i] = (row[i] + (row[i - channels] + above[i]) // 2) & 255
        elif method == 4:
            for i in positions:
                left, up, corner = row[i - channels], above[i], above[i - channels]
                target = left + up - corner
                from_left = abs(target - left)
                from_up = abs(target - up)
                from_corner = abs(target - corner)
                if from_left <= from_up and from_left <= from_corner:
                    guess = left
                elif from_up <= from_corner:
                    guess = up
                else:
                    guess = corner
                row[i] = (row[i] + guess) & 255
        yield row[channels:]
        above = row


def compare_bytes(original, edited, mask):
    """Return the comparison dict for three PNG byte strings, or raise ValueError."""
    inputs = (original, edited, mask)
    parsed = [parse(data, channels, role)
              for data, channels, role in zip(inputs, (3, 3, 1), ROLES)]
    (size, color, _), (edited_size, edited_color, _), (mask_size, _, _) = parsed
    require(size == edited_size == mask_size, "INPUTS", "dimensions differ")
    require(color == edited_color, "INPUTS",
            "BEFORE and AFTER color metadata differs")

    width = size[0]
    protected = changed = largest = 0
    left, top, right, bottom = width, None, 0, 0
    streams = [decoded_rows(packed, size, channels, role)
               for (_, _, packed), channels, role in zip(parsed, (3, 3, 1), ROLES)]
    for y, (before, after, allowed) in enumerate(zip(*streams)):
        guarded = allowed.count(0)
        require(guarded + allowed.count(255) == width, "MASK",
                "every value must be 0 or 255")
        protected += guarded
        if before == after:
            continue
        for x in range(width):
            i = x * 3
            if allowed[x] or before[i:i + 3] == after[i:i + 3]:
                continue
            changed += 1
            largest = max(largest, *(abs(before[j] - after[j])
                                     for j in range(i, i + 3)))
            left, right = min(left, x), max(right, x + 1)
            top = y if top is None else top
            bottom = y + 1

    require(protected, "MASK", "no pixels are protected")
    return {
        "protected": protected,
        "changed": changed,
        "bbox": [left, top, right, bottom] if changed else None,
        "max_channel_delta": largest,
    }


def open_guarded(path, flags):
    # Nonblocking mode keeps a named pipe from hanging before the type check.
    for option in ("O_NOFOLLOW", "O_NONBLOCK", "O_NOCTTY"):
        flags |= getattr(os, option, 0)
    return os.open(path, flags)


def read_file(path, role):
    try:
        with open(path, "rb", opener=open_guarded) as stream:
            info = os.fstat(stream.fileno())
            require(stat.S_ISREG(info.st_mode), role, "input is not a regular file")
            require(info.st_size <= MAX_FILE, role, "file is too large")
            data = stream.read(info.st_size + 1)
    except OSError:
        raise ValueError(f"{role}: file could not be read") from None
    require(len(data) == info.st_size, role, "file changed while being read")
    return data


def main(args):
    if len(args) != 3:
        print("usage: compare_pixels.py BEFORE.png AFTER.png MASK.png",
              file=sys.stderr)
        return 2
    try:
        result = compare_bytes(*(read_file(path, role)
                                 for path, role in zip(args, ROLES)))
    except ValueError as error:
        print(f"cannot compare: {error}", file=sys.stderr)
        return 2
    except MemoryError:
        print("cannot compare: not enough memory", file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 1 if result["changed"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
