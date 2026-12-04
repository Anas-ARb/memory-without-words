# Item D: what a simple CA1 readout needs from CA3, so the precision line comes from use (2026-11-07)

Paper, plus one offline check on saved keep files (`a0/decoder_check.py`, `results/decoder_check_without_cue.json`). 0 EUR, no run, no model change.

## Summary

- **A false cell harms a readout only if it makes the readout name the wrong memory.** So the line that matters is how often the recalled part decodes the cued memory, and by what margin over unrelated memories. The share of false cells is a stand-in for that.
- **Measured on 1,056 saved cue reads:** strict precision predicts decoding only weakly: memory decoded right 53% of reads below precision 0.6, and 70 to 72% from 0.6 to 1.0.
- **With the member gate (caps 8 and 12, 50% cue, x 1.0 and x 0.75), the recalled part names the right memory in 139 of 160 reads (87%):** bite 94%, danger 80%. All 21 misses name an associate: another memory from danger's visits, or the same memory elsewhere. None names an unrelated memory. Margin against unrelated memories: p10 0.71 to 0.81.
- **Without the gate (cap 8, 2 seeds):** 0 to 38% at the 50% cue for x 1.0 and x 0.75.
- **A line from use:** at least 95% of reads name the cued memory, margin over unrelated memories at least 0.5 in 90% of reads. Gated runs meet the second and miss the first at 87%. Whether associates count as errors decides the first one, so the owner's two lines map onto two readout uses.

## The readout

CA1 compares the CA3 pattern that recall added (cued cells left out, since the cued half alone always picks its own core: 1,056 of 1,056) with stored templates, one per memory core. The best cosine match is its answer. Margin = (own score minus best other) / own score.

This is the simplest readout, not a model of CA1. A real CA1 readout also has EC input, its own inhibition and learned weights. MINE: a cosine template readout is a common stand-in; I did not look up a source here.

## What the readout needs from CA3

| Need | Measure | Gated, caps 8 and 12 | Ungated, cap 8 |
|---|---|---|---|
| Recall names the cued memory | share of reads | 87% (bite 94, danger 80) | 0 to 38% |
| No unrelated memory gets close | margin over unrelated memories, p10 | 0.71 to 0.81 | -0.22 to 0.04 |
| Associates stay below the cued memory | share of reads where an associate wins | 13%, all of the misses | half of the misses |

## Two uses, two lines

| Use | Associates are | Line from the readout | Today, cap 12 gated, x 0.75 |
|---|---|---|---|
| No-forgetting store: name exactly what was cued | errors | right memory and place in at least 95% of reads | 85% place right, OUT |
| Character brain: recall brings what came with it | harmless | no unrelated memory wins, margin over unrelated at least 0.5 in 90% of reads | 0 unrelated wins; p10 margin 0.81, IN |

The 95% and 0.5 numbers are mine, not from a source, and need the owner's choice. They replace "precision 0.9" with something a readout can be scored on.

## Limits

1,056 reads from 2 memories, 4 to 8 seeds, live noise, and all drives and cue fractions pooled in the precision bins. The template readout ignores CA1's own dynamics. Danger's misses all go to memories from its visits, which is the same cell group that G2 flagged.
