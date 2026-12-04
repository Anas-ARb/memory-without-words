# r1 check: why measured spontaneous rates sit 3 to 75 times below the Brunel 2000 design, and why the daily homeostat oscillates

Date: 2026-11-01. Literature check plus my own arithmetic. Read-only on code. Scripts used for the numbers (my own, not from any paper):
`C:\Users\<user>\AppData\Local\Temp\claude\D--PP-OpenJev\81f1fd5c-e95f-4674-9800-699604850542\scratchpad\r1calc.py` and `r1adiab.py` in the same folder.

Labels: VERIFIED = checked against abstract or full text fetched today; NOT VERIFIED = from memory or a secondary source only; MINE = my derivation, not from a paper.

## 0. Short answer

1. The white-noise formula is the wrong formula for this cell. With tau_s/tau_m = 0.25 to 0.4 and a fluctuation-driven, low-rate operating point (threshold 2.2 to 2.9 free-Vm SDs above the mean), two independent colored-noise estimates (Fourcaud-Brunel shift, Rice level crossing) both put the expected rate about 3 times below the white-noise target. That accounts for most of the factor 3 to 5 at the 1.5 and 3 Hz targets.
2. The remaining factor 1 to 2.5 is the size of the known error of the first-order shift at k = sqrt(tau_s/tau_m) = 0.5 (validated only to k = sqrt(0.1)), plus probably negative Vm skew from sparse, large inhibitory shot noise, plus counting noise (2 to 14 spikes in 100 s at the lowest targets).
3. The homeostat loop gain is higher than your estimate (measured slope about 1.6 per mV, not 1.1, so gain per day about 8, not 5), and the linear relative error makes the gain grow further when the rate is high. A daily integral step with this gain is past the stability limit whether or not the sensor lag is counted. Fix: smaller per-step gain (tau_H at least about G days, or sub-daily steps), error in log rate with a floor, and no extra sensor filter.

## 1. Synaptic filtering correction (Fourcaud and Brunel 2002; Brunel, Chance, Fourcaud, Abbott 2001)

### Formula (VERIFIED via Schuecker et al. 2015 full text; FB 2002 full text NOT read)

For tau_m dV/dt = -V + mu + I_s, tau_s dI_s/dt = -I_s + sigma sqrt(tau_m) eta(t), the stationary rate to first order in k = sqrt(tau_s/tau_m) is the Brunel white-noise formula with both boundaries shifted up by the same amount:

    1/r = tau_ref + tau_m sqrt(pi) * integral from y_r to y_t of exp(u^2) (1 + erf u) du
    y_t = (theta - mu)/sigma + (alpha/2) k,   y_r = (V_r - mu)/sigma + (alpha/2) k
    alpha = sqrt(2) |zeta(1/2)| = 2.0653,  alpha/2 = 1.0326

Equivalently theta_eff = theta + sigma (alpha/2) sqrt(tau_s/tau_m), V_r,eff = V_r + same. Schuecker et al. write it in x = sqrt(2) y units as shift alpha k / sqrt(2), the same thing. Here sigma is the white-noise input amplitude, not sqrt(2) x the filtered free SD. For filtered noise the free SD is (sigma/sqrt(2)) sqrt(tau_m/(tau_m + tau_s)), so the consistent white amplitude is sigma = sqrt(2) SD sqrt(1 + k^2).

The 2001 PRL (full text read) states that the first correction to the stationary rate is of order sqrt(tau_s/tau_m) and defers its computation to ref. [15] (FB 2002); it says its own analytic calculation "is only valid for ts << tm" and uses simulations for larger tau_s. FB 2002 abstract (VERIFIED) says the analysis is an expansion in small synaptic time constant.

### Validity range (VERIFIED, Schuecker et al. 2015)

The shift is first order in k. Schuecker et al. report agreement with simulation "up to k = sqrt(0.1)", that is tau_s/tau_m = 0.1. Your case is tau_s/tau_m = 0.25 (tau_e) to 0.4 (tau_i), k = 0.5 to 0.63: outside the tested range. Schuecker et al. do not report the stationary-rate error in the low-rate regime (NOT VERIFIED either way).

### Arithmetic for your cases (MINE)

Brunel D found by solving the white-noise formula with sigma_B = sqrt(2) SD. x = (theta - mu)/SD. Effective k: tau_s 5 ms gives k^2 = 0.25; tau_s 8 ms gives k^2 = 0.40.
Shift for sigma_SD = 2 mV, k = 0.5: naive (sigma = 2.83 mV) 2.83 x 1.0326 x 0.5 = 1.46 mV; consistent (sigma = 2.83 x sqrt(1.25) = 3.16 mV) 3.16 x 1.0326 x 0.5 = 1.63 mV, but the consistent version also widens sigma, which partly cancels.

| SD | target | D (mV) | x | measured | FB naive k^2=.25 | FB consistent .25 | FB consistent .40 | Rice (E/I equal split) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.75 | 12.12 | 2.88 | 0.02 | 0.097 | 0.25 | 0.21 | 0.23 |
| 1 | 1.5 | 12.45 | 2.55 | 0.27 | 0.26 | 0.54 | 0.45 | 0.55 |
| 1 | 3.0 | 12.85 | 2.15 | 0.77 | 0.74 | 1.23 | 1.03 | 1.42 |
| 2 | 0.75 | 9.23 | 2.88 | 0.10 | 0.095 | 0.24 | 0.21 | 0.22 |
| 2 | 1.5 | 9.86 | 2.57 | 0.30 | 0.25 | 0.53 | 0.44 | 0.53 |
| 2 | 3.0 | 10.63 | 2.19 | 0.99 | 0.69 | 1.18 | 0.98 | 1.31 |
| 4 | 0.75 | 3.42 | 2.89 | 0.14 | 0.092 | 0.24 | 0.21 | 0.22 |
| 4 | 1.5 | 4.64 | 2.59 | 0.44 | 0.24 | 0.51 | 0.43 | 0.50 |
| 4 | 3.0 | 6.08 | 2.23 | 0.79 | 0.63 | 1.13 | 0.93 | 1.19 |

Rice column (MINE, standard level-crossing result, valid at low rate for a smooth V): r = (1/2pi) (SD_dV/dt / SD_V) exp(-x^2/2), and for a LIF filter of an OU current SD_dV/dt^2 / SD_V^2 = 1/(tau_m tau_s). Equal E/I variance split: sqrt(0.5 (1/(20 x 5) + 1/(20 x 8))) = 0.0901 per ms, prefactor 0.0901/(2pi) = 14.3 Hz. Example SD 2, target 1.5: 14.3 x exp(-2.57^2/2) = 14.3 x 0.0368 = 0.53 Hz.
Why it is 3 times below Brunel: the white-noise low-rate (Kramers) limit is r about x / (sqrt(2 pi) tau_m) exp(-x^2/2) with the same exponent; ratio Brunel/Rice = x sqrt(2 pi) sqrt(tau_s/tau_m) = 2.57 x 2.507 x 0.5 = 3.2 at tau_s = 5 ms. Same exponent, smaller prefactor: colored noise makes V smooth, so it crosses threshold far less often per unit time than a white-noise path that re-crosses many times.

Reading: consistent FB and Rice agree with each other (within 10 to 20%) and sit 2.5 to 3.3 times below target. Measured is a further 1.0 to 2.4 times lower (SD 2: 0.10 vs 0.22 to 0.24 is 2.2 to 2.4 x; 0.30 vs 0.44 to 0.53 is 1.5 to 1.8 x; 0.99 vs 0.98 to 1.31 is 1.0 to 1.3 x). Naive FB happens to match SD 1 and SD 2 closely (IN within 25%, except SD 2 at 3 Hz, 0.69 vs 0.99) but undershoots SD 4 (OUT, measured 1.3 to 1.8 x higher); since naive and consistent differ only at order k^2, beyond the order of the expansion, the naive match is not evidence for it. Verdict: synaptic filtering explains a factor about 3; the first-order shift cannot be trusted to better than about a factor 2 at k = 0.5 in this regime.

Counting noise (MINE): spikes in 100 s = 2, 27, 77 (SD 1); 10, 30, 99 (SD 2); 14, 44, 79 (SD 4). Poisson relative SE 1/sqrt(N) = 71%, 19%, 11%; 32%, 18%, 10%; 27%, 15%, 11%. Colored-noise LIF fires in bursts (Moreno-Bote and Parga 2006 report Fano factor and CV^2 above 1 in the subthreshold regime, VERIFIED from preprint figure caption and text), so the true error is larger. The 0.02 Hz point (2 spikes) carries almost no information; "75 times" should not be quoted.

### Moreno-Bote and Parga, larger tau_s

- 2004 PRL (abstract VERIFIED): solution for LIF with long synaptic times; claims a rate prediction "for all values of the synaptic time constant". Full text NOT read.
- 2006 PRL (preprint full text read): adiabatic expansion for slow synapses; zeroth-order rate nu_0 is the deterministic rate averaged over the stationary distribution of the slow current, refined beyond fully frozen noise; spiking is bursty in the subthreshold regime. Valid for tau_s at least comparable to tau_m.
- 2010 Neural Computation (abstract VERIFIED): adiabatic theory exact when one synaptic time scale is long, and "a good prediction of the firing rate even when the timescales of the synapses are comparable to that of the leak". Full text NOT read.
- Applied here (MINE, zeroth order only, SD 2): adiabatic rates 2.3, 3.0, 4.1 Hz (tau_s 5) and 1.3, 1.8, 2.7 Hz (tau_s 8) against measured 0.10, 0.30, 0.99. OUT by 4 to 23 times, as expected: tau_s/tau_m = 0.25 to 0.4 is the short side, where the slow limit overestimates. The 2010 paper's interpolating corrections were not read, so I cannot say how well the full theory does at k^2 = 0.25 (NOT VERIFIED).

### Mapping to this model

Your cell sits in the gap between the two expansions (short-tau_s first order and slow-tau_s adiabatic), in the low-rate regime where neither has published validation I could find. The defensible design route is to calibrate D numerically (simulate the frozen neuron, bisection on D for each sigma and target, long runs: about 1000 s at 0.75 Hz for about 750 spikes, 4% SE) or to use the Rice formula as the starting guess. Do not use the white-noise formula as the design law.

## 2. Shot noise vs diffusion

- Richardson and Swarbrick 2010 PRL (full text read): exact steady-state and modulated rates for an LIF receiving additive E and I shot noise with exponentially distributed amplitudes and instantaneous jumps (no synaptic filtering). Even "relatively modest amplitudes of 2 mV" make the diffusion rate deviate, and the diffusion approximation misses the "shot-noise skew" of the voltage distribution. Fig. 1 compares three cases with identical diffusion predictions (large E jumps, small E and I jumps, large I jumps) at fixed SD 4 mV; only the small-jump case matches diffusion. The exact sign per case is in the figure curves, which I could not read from the extracted text: direction per case NOT VERIFIED from the paper.
- Richardson 2004 PRE (abstract VERIFIED): conductance-based, delta-correlated input, Fokker-Planck; the effective-time-constant heuristic holds in the same limit as the diffusion approximation. Not a shot-noise result; relevant only if you later move to conductance synapses.
- Direction of error (MINE, standard Edgeworth reasoning): the low-rate rate is set by the upper tail of the Vm distribution. If the inhibitory input is the sparse one (160 to 640 Hz) with larger events, Vm skew is negative, the upper tail is thinner than Gaussian, and the rate falls below the Gaussian (diffusion or Rice) value.
  Size: single Poisson population through your PSP kernel (exp(-t/20) - exp(-t/tau_s)) has skew 0.40 (160 Hz), 0.29 (320 Hz), 0.20 (640 Hz) for tau_s 8 ms. If inhibition carries half the variance, total skew is about -(0.5^1.5) x 0.40 = -0.14 at 160 Hz and -0.07 at 640 Hz. Edgeworth tail factor 1 + (skew/6) He3(x), He3(2.9) = 2.9^3 - 3 x 2.9 = 15.7: 1 - 0.14 x 2.6 = 0.63 (160 Hz) and 1 - 0.07 x 2.6 = 0.81 (640 Hz). So plausibly a further factor 1.2 to 1.6, more if inhibition carries more than half the variance (Edgeworth is rough at 3 SD). This matches the sign and size of the leftover gap and its growth at the lowest target and lowest event rate (SD 1).
- Cheap decisive check: measure Vm skew in the threshold-free run you already use for mean and SD. If skew is about -0.1 or more negative, shot noise is a real part of the gap.

## 3. Homeostatic loop stability

### Your loop, linearised (MINE)

Let x_n = ln H on day n, G = d ln r / d ln H = D0 x d ln r/dD, error e = (r* - rbar)/r* (about -(ln r - ln r*) near the set point), sensor s_n = s_(n-1) + beta (G x_n - s_(n-1)), beta = 1 - e^-1 = 0.632, update x_(n+1) = x_n - s_n / tau_H. With K = G / tau_H the characteristic equation is

    z^2 - (1 + a - K beta) z + a = 0,   a = 1 - beta = 0.368

- Stable (both |z| < 1) iff K < 2 (1 + a)/beta = 2 x 1.368 / 0.632 = 4.33. Without sensor lag (beta = 1) the limit is K < 2, as you said.
- No overshoot (real positive roots) needs K beta <= (1 - sqrt(a))^2, K <= (1 - 0.607)^2 / 0.632 = 0.245. Without the sensor filter: K <= 1 (K = 1 is deadbeat).
- Gain: your slopes from the measured SD 2 runs are ln(0.30/0.10)/(9.86 - 9.23) = 1.10/0.63 = 1.74 per mV and ln(0.99/0.30)/(10.63 - 9.86) = 1.19/0.77 = 1.55 per mV, so about 1.6 per mV (your 1.1 per mV is the white-noise formula slope, ln 2 / 0.63 = 1.1). G = 1.6 x 10 = 16, K = 16/2 = 8. OUT of the stable range (limit 4.33) by a factor 1.8; at your estimate (K = 5.5) also OUT. Roots at K = 5.5: -1.92 and -0.19, a period-2 flip, which matches day-to-day bang-bang.
- Analytic check (MINE): at low rate d ln r/d mu is about (theta - mu)/SD^2 = x/SD = 2.57/2 = 1.3 per mV, so G is about D0 x / SD, which is large whenever the cell is fluctuation-driven and D0 is large compared with SD.
- Nonlinearity: the relative linear error is bounded at +1 when silent (H grows at most exp(1/2) = 1.65 per day, 0.5 to 2 takes ln 4 / 0.5 = 2.8 days) but unbounded when the rate is high (18 Hz gives e = (1.5 - 18)/1.5 = -11, so H drops by exp(-5.5) and hits the clip at once). The effective gain grows with the rate, so the down step always overshoots. This asymmetry plus K above the limit gives the 0 to 18 Hz limit cycle.

### What the literature reports

- Harnack, Pelko, Chaillet, Chitour, van Rossum 2015 PLoS Comput Biol (full text read): rate filter (tau_1 = 10 ms), sensor filter (tau_2 = 50 ms, calcium proposed), perfect integral controller on the threshold acting on the linear rate difference (r_goal typically 1 Hz). Single neuron: tau_3 > 8 ms for stability, > 220 ms for no damped oscillation. Network: the needed slowness grows with recurrence (tau_3 at least about tau_1/(1 - w m)^2 or tau_2/(1 - w m)); a 1 s network needs 420 s to avoid transient oscillation. Adding filter stages "de-stabilizes"; nonlinear f-I curves need a stricter criterion than the local slope (slope of an enveloping line through the set point); spiking sims needed about 240 ms against 64 ms predicted linearly. Code: github.com/vrossum/homeostasis (Matlab, sims.m), no licence file found via the GitHub API, so default all rights reserved: reimplement from equations only. Article CC BY 4.0.
  Mapping: same structure as yours (filter, sensor, integrator). Your exponential f-I curve means the envelope slope is far above the local slope, so linear analysis is optimistic. Their result that more filter stages hurt matches the overshoot condition above.
- Zenke, Hennequin, Gerstner 2013 PLoS Comput Biol (full text partly read): with Hebbian triplet STDP, homeostasis needs a fast rate detector (seconds to minutes); a slow detector induces lag and oscillation; for synaptic scaling, oscillation also appears when the scaling time constant is "chosen too small". Article CC BY 3.0; code statement NOT read.
- Zenke, Gerstner, Ganguli 2017 Curr Opin Neurobiol (full text read): the delay of a feedback loop must be fast relative to the run-away; the activity sensor must average "over a short timescale"; scaling rate must be "neither too fast nor too slow; if too slow, then stabilization is not possible, while if too fast, the stabilization process overshoots, causing oscillations". BCM example: oscillation when tau_w = 0.9 tau_c (sensor slower than the plasticity it controls). Experimental homeostasis: hours to days.
- Cannon and Miller 2017 J Math Neurosci (first part of full text read): two integral controllers (excitability x, multiplicative gain g); the g equation carries an extra factor g, so ln g integrates a function of the rate error, the same form as your H. Assumes time-scale separation (rate fast relative to both controllers). Failure modes shown: controller wind-up when target rates are ordered the wrong way, synaptic elimination, and a degenerate line of fixed points when the two targets are equal. Their general stability conditions are in a section I could not reach: NOT VERIFIED. CC BY 4.0; no code statement seen.
- Gjorgjieva, Evers, Eglen 2016 J Neurosci (abstract VERIFIED): a homeostatic rule tunes weak connectivity for robust propagation in a Drosophila larval motor network model, where a Hebbian rule fails. Rule form, time scales and stability conditions NOT VERIFIED (full text fetch failed).
- O'Leary and Wyllie 2011 J Physiol (abstract VERIFIED): control-theory review of neuronal homeostasis. Their specific statements on integral control and oscillation NOT VERIFIED (full text fetch failed).

### What real cells do

- Turrigiano et al. 1998 Nature (abstract VERIFIED): scaling is proportional to initial strength (multiplicative); after blocking inhibition, firing returned near control over 48 h.
- Ibata, Sun, Turrigiano 2008 Neuron (abstract VERIFIED): scaling is triggered by the cell's own firing via somatic calcium influx, CaMKIV and transcription; that is a per-cell sensor of output firing.
- Hengen et al. 2013 Neuron (abstract VERIFIED): in freely behaving rats, V1 rates fall for about 2 days of monocular deprivation, then return to baseline over the next 2 to 3 days.
- Hengen et al. 2016 Cell (abstract VERIFIED): rates return to "a precise, cell-autonomous set point" during active wake; suppressed during sleep.
- Slomowitz et al. 2015 eLife (abstract VERIFIED): in hippocampal cultures the population rate distribution is restored "without achieving local homeostasis at the single-neuron level". Per-cell set points are not universal.
- Buzsaki and Mizuseki 2014 Nat Rev Neurosci (abstract VERIFIED): firing rates are skewed, typically lognormal. This supports measuring error in log rate.
- Recovery over 2 to 5 days with a once-per-day step means the real system acts with a per-day gain well below 1 in log terms, consistent with the stability conditions above.

### Log-rate error rule

I found no paper that integrates ln(r*/r) directly as the error. Cannon and Miller integrate ln g on a rate-function error; Harnack et al. use the linear rate difference. A log-rate error rule is NOT FOUND in this search; treat it as a design choice, not a literature result. It makes the loop gain G independent of how far the rate is from target (symmetric up and down) and needs a floor for silent days (for example ln((count + 1)/T) or a minimum rate).

## 4. Summary table: who did what, under what conditions, did it work, licence, mapping

| Work | Conditions | Result | Code / licence | Mapping |
|---|---|---|---|---|
| Brunel et al. 2001 | LIF, filtered white noise, tau_s << tau_m | order sqrt(tau_s/tau_m) stationary correction; finite high-frequency response | none / journal | basis of shift; not valid at 0.25 to 0.4 |
| Fourcaud and Brunel 2002 | same, expansion in small tau_s | boundary shift alpha/2 k sigma | none / journal | gives factor about 3 here, within about 2x |
| Schuecker et al. 2015 | same | shift validated up to k = sqrt(0.1) | none seen / arXiv | your k^2 = 0.25 to 0.4 is outside |
| Moreno-Bote and Parga 2004, 2006, 2010 | slow or arbitrary tau_s, adiabatic | exact for long tau_s, claimed good near tau_m | none seen | zeroth order overshoots 4 to 23x here |
| Richardson and Swarbrick 2010 | LIF, instantaneous E/I jumps, exponential amplitudes | 2 mV jumps already break diffusion; skew matters | none seen / journal | sparse I adds negative skew, lower rate |
| Harnack et al. 2015 | rate filter, sensor, integral controller, recurrent nets | slow enough controller is stable; extra stages and nonlinearity need slower | Matlab, no licence (do not copy) | same loop structure; your gain is too high |
| Zenke et al. 2013, 2017 | Hebbian plus homeostasis | fast sensor needed; too fast scaling overshoots | CC BY articles | sensor lag plus big step gives your flip |
| Cannon and Miller 2017 | two integral controllers, multiplicative g | stable under conditions; wind-up when targets misordered | CC BY 4.0, no code seen | ln H rule is the same family |

## 5. Recommendations (MINE)

1. Replace the white-noise design law with numeric calibration of D per sigma and target (or Rice as the first guess), runs long enough for at least about 500 spikes per point.
2. Measure free Vm skew; if negative, report the shot-noise share of the gap.
3. Homeostat: drop the extra sensor filter (beta = 1) or keep it and accept slower gain; choose per-day K = G/tau_H at most about 1 (no sensor) or about 0.25 (with beta = 0.632). With G about 11 to 16 that means tau_H about 11 to 16 days (no sensor) or 45 to 65 days (with sensor), or keep tau_H = 2 days of world time but take about 8 to 30 sub-steps per day so each step's gain is small. Use log-rate error with a floor. Check against Hengen's 2 to 3 day recovery as the biological target.

## Sources

| # | Source | DOI | PMID | Read |
|---|---|---|---|---|
| 1 | Brunel N, Chance FS, Fourcaud N, Abbott LF. Phys Rev Lett 86:2186 (2001) | 10.1103/PhysRevLett.86.2186 | 11289886 | full text |
| 2 | Fourcaud N, Brunel N. Neural Comput 14:2057 (2002) | 10.1162/089976602320264015 | 12184844 | abstract only; formula via #3 |
| 3 | Schuecker J, Diesmann M, Helias M. Phys Rev E 92:052119 (2015), arXiv 1411.0432 | 10.1103/PhysRevE.92.052119 | NOT VERIFIED | full text (arXiv) |
| 4 | Moreno-Bote R, Parga N. Phys Rev Lett 92:028102 (2004) | 10.1103/PhysRevLett.92.028102 | 14753971 | abstract |
| 5 | Moreno-Bote R, Parga N. Phys Rev Lett 96:028101 (2006), arXiv 0710.2301 | 10.1103/PhysRevLett.96.028101 | NOT VERIFIED | full text (preprint) |
| 6 | Moreno-Bote R, Parga N. Neural Comput 22:1528 (2010) | 10.1162/neco.2010.06-09-1036 | 20100073 | abstract |
| 7 | Badel L. Phys Rev E 84:041919 (2011), level crossing for colored noise | 10.1103/PhysRevE.84.041919 | 22181187 | abstract (Rice arithmetic here is mine) |
| 8 | Richardson MJE, Swarbrick R. Phys Rev Lett 105:178102 (2010) | 10.1103/PhysRevLett.105.178102 | NOT VERIFIED | full text |
| 9 | Richardson MJE. Phys Rev E 69:051918 (2004) | 10.1103/PhysRevE.69.051918 | 15244858 | abstract |
| 10 | Harnack D, Pelko M, Chaillet A, Chitour Y, van Rossum MCW. PLoS Comput Biol 11:e1004357 (2015) | 10.1371/journal.pcbi.1004357 | NOT VERIFIED (PMC4495932) | full text |
| 11 | Zenke F, Hennequin G, Gerstner W. PLoS Comput Biol 9:e1003330 (2013) | 10.1371/journal.pcbi.1003330 | NOT VERIFIED (PMC3828150) | full text, first 100k chars |
| 12 | Zenke F, Gerstner W, Ganguli S. Curr Opin Neurobiol 43:166 (2017) | 10.1016/j.conb.2017.03.015 | NOT VERIFIED | full text |
| 13 | Cannon J, Miller P. J Math Neurosci 7:1 (2017) | 10.1186/s13408-017-0043-7 | 28097513 | full text, first part only |
| 14 | Gjorgjieva J, Evers JF, Eglen SJ. J Neurosci 36:3722 (2016) | 10.1523/JNEUROSCI.2511-15.2016 | 27030758 | abstract |
| 15 | O'Leary T, Wyllie DJA. J Physiol 589:4811 (2011) | 10.1113/jphysiol.2011.210179 | 21825033 | abstract |
| 16 | Turrigiano GG et al. Nature 391:892 (1998) | 10.1038/36103 | 9495341 | abstract |
| 17 | Ibata K, Sun Q, Turrigiano GG. Neuron 57:819 (2008) | 10.1016/j.neuron.2008.02.031 | 18367083 | abstract |
| 18 | Hengen KB et al. Neuron 80:335 (2013) | 10.1016/j.neuron.2013.08.038 | 24139038 | abstract |
| 19 | Hengen KB et al. Cell 165:180 (2016) | 10.1016/j.cell.2016.01.046 | 26997481 | abstract |
| 20 | Slomowitz E et al. eLife 4:e04378 (2015) | 10.7554/eLife.04378 | 25556699 | abstract |
| 21 | Buzsaki G, Mizuseki K. Nat Rev Neurosci 15:264 (2014) | 10.1038/nrn3687 | 24569488 | abstract |
| 22 | Brunel N. J Comput Neurosci 8:183 (2000) (white-noise formula, as used in the design) | 10.1023/A:1008925309027 | 10809012 | NOT VERIFIED (not re-read) |

No email or personal data was sent to any service; Unpaywall was not used. No .env file was read.
