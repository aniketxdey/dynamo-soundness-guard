# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""guardcheck: differential testing of TorchDynamo guard soundness.

A guard is sound for a value pair (a, b) when a frame compiled for ``a`` is
never reused for ``b`` if that would change the result. guardcheck compiles a
small function, feeds it a, b, a through one delivery channel, compares every
result with eager execution and reports how Dynamo decided each call: reused a
cache entry, recompiled because a named guard failed, or broke the graph.
"""

from .cases import CASES, Case
from .channels import CHANNELS
from .oracle import Observation, Verdict, check

__all__ = ["CASES", "CHANNELS", "Case", "Observation", "Verdict", "check"]
__version__ = "0.1.0"
