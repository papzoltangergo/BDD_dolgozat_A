from behave import given, when, then
from src.number_range import is_in_range

@given('number is "{number:g}"')
def number_range_given(context, number):
    context.number = number

@given('minimum value is "{min_v:g}"')
def min_number_range_given(context, min_v):
    context.min_v = min_v

@given('maximum value is "{max_v:g}"')
def max_number_range_given(context, max_v):
    context.max_v = max_v

@when("I ask whether it's in range")
def number_range_when(context):
    context.actual_answer = is_in_range(context.number, context.min_v, context.max_v)


@then('I should be told "{expected_answer}"')
def number_range_then(context, expected_answer):
    assert context.actual_answer == expected_answer, \
        f"Expected '{expected_answer}', but got '{context.actual_answer}'"
# 