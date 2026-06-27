"""
crossrun_read — config0-input-vars A→B cross-run PROOF stack (CONSUMER side).

Stack B (``dependencies: [<upstream_name>]``): reads upstream stack A's
``run_output`` ACROSS the run boundary with ``stack.get_run_output(upstream_name)``.
The SaaS injects the ``{dependency_name: run_id}`` map into B's env as
``DEPENDENCY_RUN_IDS``; ``get_run_output`` resolves the name → A's run_id → A's
``run_output`` row, returning A's recorded value. B then records what it read as its
OWN ``run_output`` so the resolved value is visible in QHost as well as the worker
logs. No terraform.
"""

def run(stackargs):

    stack = newStack(stackargs)

    stack.parse.add_optional(key="upstream_name",
                             types="str",
                             default="stack_a")

    stack.init_variables()

    stack.logger.debug(
        f"crossrun_read: reading run_output of upstream={stack.upstream_name} "
        f"(my run_id={stack.run_id})"
    )

    upstream_output = stack.get_run_output(stack.upstream_name)

    stack.logger.debug(
        f"crossrun_read: RESOLVED upstream={stack.upstream_name} "
        f"output={upstream_output}"
    )

    stack.record_run_output(
        value={
            "read_from_upstream": upstream_output,
            "upstream_name": stack.upstream_name,
        },
        labels={"role": "consumer", "proof": "crossrun"},
    )

    return stack.get_results()
