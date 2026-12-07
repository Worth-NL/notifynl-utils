import pytest

from notifications_utils.field import Field
from notifications_utils.template import HTMLEmailTemplate

MARKUP = '<a href="https://example.com">klik hier</a>'


@pytest.mark.parametrize("value", [MARKUP, ["<b>een</b>", "twee"], 3])
def test_value_shown_by_a_conditional_placeholder_is_rendered_like_any_other_value(value):
    values = {"show": "yes", "name": value}

    assert str(Field("((show??name))", values, html="escape")) == str(Field("((name))", values, html="escape"))


def test_value_shown_by_a_conditional_placeholder_in_an_email():
    template = HTMLEmailTemplate(
        {"content": "((show??name))", "subject": "Onderwerp", "template_type": "email"},
        {"show": "yes", "name": MARKUP},
    )

    assert MARKUP not in str(template)
    assert "&lt;a href=" in str(template)


def test_value_shown_by_a_conditional_placeholder_is_unchanged_in_plain_text():
    values = {"show": "yes", "name": MARKUP}

    assert str(Field("((show??name))", values, html="passthrough")) == MARKUP


@pytest.mark.parametrize(
    "content, values, expected",
    (
        ("((show??Bedankt))", {"show": "yes"}, "Bedankt"),
        ("((show??name))", {"show": "no", "name": "Jo"}, ""),
        ("((show??a??b))", {"show": "yes", "a": "Jo"}, "a??b"),
    ),
)
def test_conditional_placeholder_keeps_literal_and_hidden_text(content, values, expected):
    assert str(Field(content, values, html="escape")) == expected
