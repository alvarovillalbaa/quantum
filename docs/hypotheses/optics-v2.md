# Two follow-up experiments after optics v1

The v1 lookahead method did not consistently outperform one-step scheduling.
It approximated the distribution of remaining demand by its mean. Can explicit
branching on contact success improve expected service? Use 256 new independent
four-pass episodes per v1 family with seeds 510131–510133. Preserve the same
geometry splits, cost, weather and demand assumptions. Compare the exact
finite-horizon policy, frozen v1 planner and aware greedy with the same
information. Integrate over possible weather instead of grading a single
draw. Include a calibration stress case in which true clear probability is
1 minus the forecast. Compare exact planning with a one-step policy in that
case too. No claims about real forecast distributions.

The v1 single-pair test tied across readouts, yet the 128-pair experiment
favored the singlet. Compute Bayes error exactly by summing the binomial
likelihoods of independent pairs, including erasures. Search the minimum
relative pair detection efficiency needed for the singlet to match separate
diagonal measurements on product inputs. Predeclare angles 0.08, 0.20, 0.26,
0.32 radians, correlations 0.50 and 0.86, photon efficiencies 0.3, 0.75 and
0.9 and block lengths 1, 16, 128. Compare each threshold against equal
throughput and against the one-pair identity. Product inputs with joint Bell
readout remain a separate control in v1.

These follow-ups are descriptive simulator studies motivated by v1.
Do not update its candidates or decisions. New source, controls, outputs and
the v1 parent digest are preserved separately. Stop at these fixed grids.
