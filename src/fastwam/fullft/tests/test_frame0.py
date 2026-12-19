"""12-19: robomme_policy.frame_fingerprint (FableAnswer v34 2.6 item 3(a): the same episode's first frame on two machines)."""
import base64

import numpy as np

from fastwam.fullft.robomme_policy import frame_fingerprint


def test_fingerprint_fields_and_thumbnail():
    img = (np.arange(224 * 224 * 3) % 251).reshape(224, 224, 3).astype(np.uint8)
    d = frame_fingerprint(img)
    assert d["shape"] == [224, 224, 3] and d["thumb_shape"] == [28, 28, 3]
    t = np.frombuffer(base64.b64decode(d["thumb_b64"]), np.uint8).reshape(d["thumb_shape"])
    assert abs(float(t.mean()) - float(img.mean())) < 1.0
    assert d == frame_fingerprint(img.copy())                       # deterministic
    other = img.copy(); other[0, 0, 0] ^= 1
    assert frame_fingerprint(other)["sha256"] != d["sha256"]       # one bit changes the hash
