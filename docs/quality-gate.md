# Quality Gate Proof (2026-12-29)

I replaced the refusal rule in the prompt with "guess a plausible answer" and opened a pull request.

- The `evals` check failed: U01 and U02 did not refuse
- First attempt: the merge was still allowed, because the check was not required
- After making `evals` a required check, the merge was blocked

![Merge blocked by the required evals check](images/quality-gate-blocked.png)
