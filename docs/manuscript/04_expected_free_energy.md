# Action: Variational vs Expected Free Energy {#sec:expected-free-energy}

In [@sec:generative-model], variational free energy $F[q]$ evaluates a
candidate belief after an observation. The posterior is its minimizing
belief. Here **expected free energy** $G(a)$ scores a candidate action over
outcomes that it could produce. It uses the current belief $q(s)$, an outcome
model $p(o \mid s,a)$, and a strictly positive preference distribution
$p_{\text{pref}}(o)$. The implementation in `src/expected_free_energy.py`
subtracts both expected log preference and expected information gain.

$$
G(a) \;=\; -\underbrace{\mathbb{E}_{q(o\mid a)}\big[\ln p_{\text{pref}}(o)\big]}_{\text{pragmatic value}}
\;-\; \underbrace{\mathbb{E}_{q(o\mid a)}\!\big[\mathrm{KL}[\,q(s\mid o,a)\,\Vert\,q(s)\,]\big]}_{\text{epistemic value}}.
$$ {#eq:efe}

**Pragmatic value** is expected log preference in nats. **Epistemic value**
is the expected information gain about the hidden state, equal to the
nonnegative mutual information $I(s; o \mid a)$. The decision-value example
in [@sec:decision-value] evaluates a separate objective in utility units.

[@fig:efe] shows why that unification matters. An agent is unsure which of two
contexts holds ($q(s) = ({{BELIEF_S0}}, {{BELIEF_S1}})$) and can take one of two actions:
a noisy **cue** that carries ${{EFE_CUE_EPISTEMIC}}$ nats of context
information or a **bet** whose payoff is independent of context. Under flat
preferences (panel a) both actions have the same preference cost. The cue's
information gain gives it the lower $G$ (${{EFE_FLAT_CUE}}$ versus
${{EFE_FLAT_BET}}$ nats). Under sharp preferences (panel b) the bet's
preference advantage gives it the lower $G$ (${{EFE_SHARP_BET}}$ versus
${{EFE_SHARP_CUE}}$ nats). The prior and outcome channels stay fixed in this
comparison. In general the ranking depends on the belief, the channels, and
the preferences.

The same channels give a direct check of the distinction. For each action and
possible outcome, the minimized variational free energy equals the predictive
surprise $-\ln q(o\mid a)$. Averaging those minima over outcomes gives the
predictive entropy $H_q(O\mid a)$. Its values are ${{EFE_CUE_PREDICTIVE_ENTROPY}}$
nats for the cue and ${{EFE_BET_PREDICTIVE_ENTROPY}}$ nats for the bet.
Minimizing this entropy chooses the bet. Under flat preferences, minimizing
$G$ chooses the cue because [@eq:efe] rewards information gain.

![**One rule yields explore and exploit.** An agent uncertain between two
contexts ($q(s)=({{BELIEF_S0}},{{BELIEF_S1}})$) chooses between a noisy cue
(epistemic value ${{EFE_CUE_EPISTEMIC}}$ nats) and a context-independent bet
(epistemic value $0$). Bars are expected free energy $G$ per action (lower is
chosen); each is annotated with its pragmatic/epistemic split. **(a) Flat
preferences:** the epistemic term dominates, so the agent explores (cue,
$G={{EFE_FLAT_CUE}}$). **(b) Sharp preferences:** the pragmatic term dominates, so the same
$\arg\min G$ rule exploits (bet, $G={{EFE_SHARP_BET}}$). A single rule; the balance of $G$'s
two terms — not a hand-coded switch — is what turns over between the panels.
Rendered deterministically by
`scripts/generate_efe_figure.py` over the tested core in
`src/expected_free_energy.py`.](../../output/figures/expected_free_energy.png){#fig:efe width=92%}
