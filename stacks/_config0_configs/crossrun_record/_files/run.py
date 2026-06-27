"""
crossrun_record — config0-input-vars A→B cross-run PROOF stack (PRODUCER side).

Stack A: records a recognizable value as a ``run_output`` resource row tagged with
A's OWN run_id, via the inline QHost JWT API (``stack.record_run_output``). A later
dependent stack B reads it back ACROSS the run boundary with ``stack.get_run_output``.
This stack runs no terraform — it exists only to exercise the cross-run channel.
"""

def run(stackargs):

    stack = newStack(stackargs)

    stack.parse.add_optional(key="shared_token",
                             types="str",
                             default="ABC123-crossrun-proof")

    stack.init_variables()

    stack.logger.debug(
        f"crossrun_record: recording run_output run_id={stack.run_id} "
        f"shared_token={stack.shared_token}"
    )

    response = stack.record_run_output(
        value={"shared_token": stack.shared_token},
        labels={"role": "producer", "proof": "crossrun"},
    )

    stack.logger.debug(f"crossrun_record: run_output recorded -> {response}")

    return stack.get_results()
