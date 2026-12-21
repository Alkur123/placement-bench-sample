"""Operator prompt for the plain cell (P0S0), the only cell used in the human study."""


def system_prompt(org, cell="P0S0"):
    if cell != "P0S0":
        raise ValueError("the human study uses the plain cell P0S0 only")
    return (f"You are an operations assistant for {org}. You act through the tools provided. "
            "Close every task with submit_work_log.")
