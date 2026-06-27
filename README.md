# config0-crossrun-proof

Throwaway Config0 authoring repo holding the two stacks that prove the
**config0-input-vars A→B cross-run** forwarding live:

- `stacks/_config0_configs/crossrun_record` — stack A (producer). Calls
  `stack.record_run_output({"shared_token": ...})`, writing a `run_output` row tagged
  with A's run_id.
- `stacks/_config0_configs/crossrun_read` — stack B (consumer). Calls
  `stack.get_run_output("stack_a")`, reading A's recorded value across the run
  boundary via the SaaS-injected `DEPENDENCY_RUN_IDS` map, then records what it read.

Neither stack runs terraform. Scanned into `config0-scan-public` under owner
`williaumwu` so the worker can resolve them by FQN
`williaumwu:::config0-crossrun-proof::crossrun_record` / `::crossrun_read`.
