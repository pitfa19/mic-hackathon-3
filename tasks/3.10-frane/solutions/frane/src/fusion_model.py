"""Combines version 1's hand-made line numbers with the line network. Causal: running averages of the past + GRU."""
import torch, torch.nn as nn, torch.nn.functional as F


def netfeat(n, e):
    """line network internals used downstream: GRU state, recent-minus-past change, its own 6 outputs"""
    m = n; T = e.shape[1]; k = torch.arange(1, T + 1, dtype=e.dtype, device=e.device)[None, :, None]; cs = torch.cumsum(e, 1); rec = (cs - F.pad(cs, (0, 0, 16, 0))[:, :T]) / torch.clamp(k, max=16)
    h = F.silu(m.mix(torch.cat([e, rec, rec - cs / k], -1))); g, _ = m.gru(h); return torch.cat([g, h, m.out(torch.cat([g, h], -1))], -1)


class Fuse(nn.Module):
    def __init__(s, d, hid=96):
        super().__init__(); s.register_buffer("mu", torch.zeros(d)); s.register_buffer("sd", torch.ones(d))
        s.drop = nn.Dropout(.15); s.inp = nn.Linear(d, hid); s.gru = nn.GRU(hid, hid, batch_first=True); s.out = nn.Sequential(nn.Linear(2 * hid, 64), nn.SiLU(), nn.Dropout(.15), nn.Linear(64, 6))
    def forward(s, x, h=None, state=False):
        x = torch.clamp((torch.nan_to_num(x) - s.mu) / s.sd, -6, 6); x = F.silu(s.inp(s.drop(x))); g, h = s.gru(x, h); o = s.out(torch.cat([g, x], -1)); return (o, h) if state else o
