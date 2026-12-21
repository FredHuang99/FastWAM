"""12-21 (H-24): the test set's inference seeds enter the noise key; seeds give different, reproducible streams and
the unseeded key is unchanged."""
import torch

from fastwam.fullft.robomme_policy import noise_for


def test_seed_salts_differ_and_repeat():
    a7 = noise_for(3, 40, 7, "seed7")
    assert torch.equal(a7, noise_for(3, 40, 7, "seed7"))
    assert not torch.equal(a7, noise_for(3, 40, 7, "seed42"))
    assert not torch.equal(a7, noise_for(3, 40, 7, "seed0"))
    assert not torch.equal(a7, noise_for(3, 40, 7, ""))


def test_unseeded_key_unchanged():
    # the key before 12-21: "robomme-closed-loop|<episode>|<frame>" with no salt
    import hashlib
    key = "robomme-closed-loop|3|40"
    g = torch.Generator().manual_seed(int(hashlib.sha256(key.encode()).hexdigest()[:15], 16))
    assert torch.equal(noise_for(3, 40, 7, ""), torch.randn(1, 32, 7, generator=g))
