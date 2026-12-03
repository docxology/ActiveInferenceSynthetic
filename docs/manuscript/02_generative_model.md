# Perception as Inference {#sec:generative-model}

This finite example shows how minimization of variational free energy recovers
Bayesian inference under a specified generative model. The numerical descent
in `src/generative_model.py` is checked against direct Bayes conditioning.

A system holds a **generative model** of a hidden cause $x$ and a sensation
$s$: a prior $p(x)$ over states and a likelihood $p(s \mid x)$ saying which
sensations each state tends to produce. Together they fix the joint
$p(s, x) = p(s \mid x)\,p(x)$, the evidence $p(s) = \sum_x p(s, x)$, and — by
Bayes' rule — the posterior $p(x \mid s) = p(s, x) / p(s)$. The system never
sees $x$; it only ever has $s$ and its own model. Inference is the problem of
recovering $p(x \mid s)$ from those.

The variational objective for a candidate belief $q(x)$ can be evaluated from
the prior and likelihood without computing the evidence $p(s)$ first. It is
the **variational free energy**.

$$
F[q] \;=\; \underbrace{\mathrm{KL}\!\left[q(x)\,\Vert\,p(x)\right]}_{\text{complexity}}
\;-\; \underbrace{\mathbb{E}_{q}\!\left[\ln p(s \mid x)\right]}_{\text{accuracy}}.
$$ {#eq:vfe}

For positive evidence and beliefs whose support lies within the posterior's,
the nonnegativity of KL divergence gives an upper bound on surprise,
$F[q] = -\ln p(s) + \mathrm{KL}\!\left[q \Vert p(x \mid s)\right] \ge -\ln p(s)$.
Over all beliefs on that support, the unique minimizing belief is
$p(x \mid s)$ and the minimum value is $-\ln p(s)$. The finite teaching model
also computes both quantities by direct conditioning as references.

[@fig:belief] shows this happening. Take a two-state model with prior
$p(x) = ({{PRIOR_X0}}, {{PRIOR_X1}})$ and a likelihood under which state $x_0$ makes the observed
sensation $s$ far more probable than $x_1$ does. Panel (a) starts from a
uniform belief and descends on $F$ in softmax coordinates. The descent
requires a positive joint mass $p(s,x)$ for each state and moves the belief
toward the direct Bayes reference $p(x_0 \mid s) = {{POSTERIOR_X0_FRAC}} \approx
{{POSTERIOR_X0}}$. In the displayed run, $F$ decreases monotonically toward
the surprise $-\ln p(s)$ (dashed line). The shaded gap is
$\mathrm{KL}\!\left[q_t \Vert p(x \mid s)\right]$. At a finite step the
numerical belief is an approximation to the posterior.

*Accuracy* rewards beliefs that explain the observation, and *complexity*
penalizes departure from the prior. [@sec:expected-free-energy] introduces
the policy objective for future outcomes, which includes a preference cost
and an information reward.

![**Perception as free-energy minimization.** A two-state generative model
(prior $p(x)=({{PRIOR_X0}},{{PRIOR_X1}})$; likelihood favouring $x_0$ for the observed $s$). **(a)**
The uniform start (grey) and an intermediate descent iterate (blue) are shown
beside the independently computed posterior $p(x\mid s)$ (orange). **(b)** In
this run $F[q_t]$ decreases monotonically toward the surprise $-\ln p(s)$
(dashed). The shaded gap is $\mathrm{KL}[q_t\Vert p(x\mid s)]$. Rendered
deterministically by `scripts/generate_belief_update_figure.py` over the tested
core in `src/generative_model.py`.](../../output/figures/belief_update.png){#fig:belief width=92%}
