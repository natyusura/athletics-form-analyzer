#!/usr/bin/env python3
"""PNG を左上基準で切り出す小道具。

ヘッドレス Chromium のスクリーンショットはウィンドウ寸法で保存され、
ビューポート外の余白が下に付く。この環境の ffmpeg は PNG デコーダを
持たないため、zlib だけで完結する最小限のクロッパを用意した。
対応は 8bit の RGB / RGBA（非インターレース）のみ。
"""
import struct, sys, zlib

def chunks(data):
    i = 8
    while i < len(data):
        (ln,) = struct.unpack(">I", data[i:i+4])
        typ = data[i+4:i+8]
        yield typ, data[i+8:i+8+ln]
        i += 8 + ln + 4

def chunk(typ, payload):
    return struct.pack(">I", len(payload)) + typ + payload + \
           struct.pack(">I", zlib.crc32(typ + payload) & 0xffffffff)

def paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)

def crop(src, dst, cw, ch, ox=0, oy=0):
    raw = open(src, "rb").read()
    idat = b""
    for typ, payload in chunks(raw):
        if typ == b"IHDR":
            w, h, depth, color, _, _, interlace = struct.unpack(">IIBBBBB", payload)
        elif typ == b"IDAT":
            idat += payload
    if depth != 8 or color not in (2, 6) or interlace:
        sys.exit(f"未対応の PNG 形式です (depth={depth}, color={color})")

    bpp = 3 if color == 2 else 4
    stride = w * bpp
    data = zlib.decompress(idat)

    rows, prev = [], bytearray(stride)
    for y in range(h):
        ft = data[y * (stride + 1)]
        line = bytearray(data[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if   ft == 1: line[x] = (line[x] + a) & 0xff
            elif ft == 2: line[x] = (line[x] + b) & 0xff
            elif ft == 3: line[x] = (line[x] + (a + b) // 2) & 0xff
            elif ft == 4: line[x] = (line[x] + paeth(a, b, c)) & 0xff
        rows.append(line); prev = line

    cw, ch = min(cw, w - ox), min(ch, h - oy)
    out = bytearray()
    for y in range(oy, oy + ch):
        out += b"\x00" + rows[y][ox * bpp:(ox + cw) * bpp]

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", cw, ch, 8, color, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(out), 9))
           + chunk(b"IEND", b""))
    open(dst, "wb").write(png)
    print(f"{cw}x{ch}")

if __name__ == "__main__":
    a = sys.argv[1:]
    crop(a[0], a[1], int(a[2]), int(a[3]), int(a[4]) if len(a) > 4 else 0,
         int(a[5]) if len(a) > 5 else 0)
