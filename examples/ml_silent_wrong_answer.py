# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Silent wrong answers from missing descriptor guards, in model-shaped code.

Example A: a feature-wise combine block. Two instances of one nn.Module class
share the compiled code of ``forward``; each stores a Tensor method descriptor
(``torch.Tensor.add`` for a residual, ``torch.Tensor.mul`` for a gate) as its
combine op. Missing guard: method descriptors (fixed upstream by fcba91cc,
still shipped in torch 2.15.0).

Example B: a multi-task loss whose weight is selected by a field of a
``dataclass(slots=True)`` config. Slotted dataclass fields are
member_descriptor objects, so ``LossWeights.recon`` is a typed, refactor-safe
handle on a field. Two losses from one factory share a compiled frame.
Missing guard: member descriptors (this project's fix).

Run:  python examples/ml_silent_wrong_answer.py
Exit status is 1 when any compiled result differs from eager.
"""

from __future__ import annotations

import dataclasses
import sys
import warnings

import torch
import torch.nn as nn
import torch.nn.functional as F

warnings.filterwarnings("ignore")
torch.manual_seed(0)


# ---------------------------------------------------------------- Example A
class Combine(nn.Module):
    def __init__(self, dim: int, op) -> None:
        super().__init__()
        self.proj = nn.Linear(dim, dim)
        self.op = op

    def forward(self, h: torch.Tensor) -> torch.Tensor:
        return self.op(h, self.proj(h))


def example_a() -> bool:
    torch._dynamo.reset()
    h = torch.randn(4, 8)
    residual, gate = Combine(8, torch.Tensor.add), Combine(8, torch.Tensor.mul)
    eager = [residual(h), gate(h)]
    compiled = [torch.compile(residual, backend="eager")(h), torch.compile(gate, backend="eager")(h)]
    ok = all(torch.allclose(e, c) for e, c in zip(eager, compiled, strict=True))
    print(f"A  residual vs gate block (Tensor method descriptor): {'ok' if ok else 'WRONG'}")
    if not ok:
        print(f"   gate block max |eager - compiled| = {(eager[1] - compiled[1]).abs().max():.4f}")
    return ok


# ---------------------------------------------------------------- Example B
@dataclasses.dataclass(slots=True)
class LossWeights:
    recon: float = 1.0
    kl: float = 0.05


def make_term(field):
    """A loss term weighted by one field of the config."""

    def term(pred: torch.Tensor, target: torch.Tensor, w: LossWeights) -> torch.Tensor:
        return field.__get__(w) * F.mse_loss(pred, target)

    return term


def example_b() -> bool:
    torch._dynamo.reset()
    pred, target, w = torch.randn(16), torch.randn(16), LossWeights()
    recon_term, kl_term = make_term(LossWeights.recon), make_term(LossWeights.kl)
    eager = recon_term(pred, target, w) + kl_term(pred, target, w)
    compiled = torch.compile(recon_term, backend="eager")(pred, target, w) + torch.compile(kl_term, backend="eager")(
        pred, target, w
    )
    ok = torch.allclose(eager, compiled)
    print(f"B  multi-task loss via slotted-dataclass field (member descriptor): {'ok' if ok else 'WRONG'}")
    if not ok:
        print(
            f"   total loss eager={eager.item():.4f} compiled={compiled.item():.4f}"
            f" (kl term weighted {LossWeights.recon.__get__(w)} instead of {w.kl})"
        )
    return ok


if __name__ == "__main__":
    print(f"torch {torch.__version__} ({torch.version.git_version[:8]})")
    results = [example_a(), example_b()]
    sys.exit(0 if all(results) else 1)
