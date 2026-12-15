"""Puts the "Restored" mark beside EPISODE I on the title screen (data/title.jpg)."""
import hashlib
from pathlib import Path

import cv2 as cv
import numpy as np

KEY = "data/title.jpg"
US_SHA256 = "bfded06024ba3b4c800440a7a309f5c3c9745c15d73da5cb4ba6c45a2306d177"
MARK = Path(__file__).resolve().parent / "restored-mark.png"
PLACE = (328, 200)          # top left corner of the mark, right of EPISODE I
QUALITY = 95                # the game's own picture is a baseline 4:4:4 JPEG of about quality 80


def marked(logo):
    """The JPEG logo with the mark laid over it, as a new baseline 4:4:4 JPEG."""
    if hashlib.sha256(logo).hexdigest() != US_SHA256:
        raise ValueError(f"Wrong or unsupported US edition at {KEY}")
    base = cv.imdecode(np.frombuffer(logo, np.uint8), cv.IMREAD_COLOR).astype(np.float64)
    mark = cv.imdecode(np.frombuffer(MARK.read_bytes(), np.uint8), cv.IMREAD_UNCHANGED).astype(np.float64)
    if base is None or mark is None or mark.shape[2] != 4:
        raise ValueError("Could not read the title pictures")
    x, y = PLACE
    h, w, _ = mark.shape
    a = mark[..., 3:] / 255
    base[y:y + h, x:x + w] = mark[..., :3] * a + base[y:y + h, x:x + w] * (1 - a)
    ok, data = cv.imencode(".jpg", np.rint(base).clip(0, 255).astype(np.uint8),
                           [cv.IMWRITE_JPEG_QUALITY, QUALITY,
                            cv.IMWRITE_JPEG_SAMPLING_FACTOR, cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    if not ok:
        raise ValueError("Could not write the title picture")
    return data.tobytes()
