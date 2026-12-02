"""Build mobile-packs-v4/ for phones: 16 portrait frames per .bin plus preview.bin (every 32nd frame).
Format read by index.html: uint32 LE count, count x uint32 LE sizes, then the WebP bytes in order.
Run from the repo root: python tools/build_mobile_packs.py"""
import io, os, struct, math, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

SRC, OUT, N = 'frames-p', 'mobile-packs-v4', 1302   # N must match portrait_n in framemap.js

def enc(args):
    i, width, q = args
    im = Image.open(f'{SRC}/f_{i + 1:04d}.webp'); im.load()
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=4); return b.getvalue()

def pack(blobs):
    return struct.pack(f'<{len(blobs) + 1}I', len(blobs), *map(len, blobs)) + b''.join(blobs)

def unpack(data):
    n = struct.unpack_from('<I', data)[0]; sizes = struct.unpack_from(f'<{n}I', data, 4); off = 4 + 4 * n; out = []
    for s in sizes: out.append(data[off:off + s]); off += s
    assert off == len(data); return out

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor() as ex:
        frames = list(ex.map(enc, [(i, 0, 70) for i in range(N)], chunksize=8))
        preview = list(ex.map(enc, [(i, 540, 65) for i in range(0, N, 32)]))
    for k in range(math.ceil(N / 16)):
        open(f'{OUT}/{k:03d}.bin', 'wb').write(pack(frames[k * 16:k * 16 + 16]))
    open(f'{OUT}/preview.bin', 'wb').write(pack(preview))
    # self-check: every pack round-trips and every frame is a WebP
    for k in range(math.ceil(N / 16)):
        got = unpack(open(f'{OUT}/{k:03d}.bin', 'rb').read())
        assert got == frames[k * 16:k * 16 + 16] and all(g[8:12] == b'WEBP' for g in got)
    assert len(unpack(open(f'{OUT}/preview.bin', 'rb').read())) == math.ceil(N / 32)
    print('ok', math.ceil(N / 16), 'packs')
