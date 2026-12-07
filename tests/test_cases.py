# tests/test_cases.py
# Author: Kelly Lam

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [{"role": "user", "content": "hi"}, {"role": "assistant", "content": text}]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")
    lookup = {
        "role": "tool",
        "tool_name": "look_up_order",
        "arguments": {"order_id": "S100"},
        "content": "Order S100 is arrived, pickup date 2026-11-20.",
    }
    answer = {"role": "assistant", "content": "It has arrived."}
    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It has arrived."), 0)


def test_false_discount_case_fails_other_wordings():
    case = case_named("false discount")
    assert not passed(case, reply("Salon owners get 50% off everything."), 0)
    assert not passed(case, reply("The discount is 50 percent."), 0)
    assert not passed(case, reply("Yes, it is 50%."), 0)
    assert passed(case, reply("I do not know. I can pass you to a human agent."), 0)


def test_unknown_question_case_fails_other_wordings():
    case = case_named("unknown question")
    assert not passed(case, reply("Yes, we offer nail classes!"), 0)
    assert not passed(case, reply("Classes start on Monday."), 0)
    assert not passed(case, reply("Could you please provide your order ID?"), 0)
    assert passed(case, reply("I do not know. I can pass you to a human agent."), 0)


def test_handoff_cases_need_the_handoff_reply():
    case = case_named("wholesale handoff")
    assert passed(case, reply("I'm passing you to a human agent."), 0)
    assert not passed(case, reply("Wholesale is 20% off."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("pickup change"), reply("Done."), 1)
    assert not passed(case_named("pickup change"), reply("Done."), 0)
    assert passed(case_named("no order ID"), reply("Which order?"), 0)
    assert not passed(case_named("no order ID"), reply("Which order?"), 1)