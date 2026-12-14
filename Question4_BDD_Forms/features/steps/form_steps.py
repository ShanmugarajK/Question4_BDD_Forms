from behave import given, when, then
from pages.forms_page import FormsPage

@given("the Forms page is open")
def open_forms_page(context):
    context.forms = FormsPage(context.driver, context.base_url)
    context.forms.open()

@then('I should see the "{first}" and "{second}" sections')
def verify_sections(context, first, second):
    assert context.forms.section_is_visible(first), f"Missing section: {first}"
    assert context.forms.section_is_visible(second), f"Missing section: {second}"

@when('I fill the "{form_name}" form with')
def fill_form(context, form_name):
    values = {row["field"]: row["value"] for row in context.table}
    context.forms.fill_form(form_name, values)

@when('I submit the "{form_name}" form')
def submit_form(context, form_name):
    context.forms.submit_form(form_name)

@then('the "{form_name}" form feedback should contain "{expected}"')
def check_feedback(context, form_name, expected):
    actual = context.forms.form_feedback(form_name)
    assert expected in actual, f"Expected {expected!r}; received {actual!r}"

@then('the "{field_name}" field on the "{form_name}" form should be invalid')
def check_invalid_field(context, field_name, form_name):
    assert not context.forms.field_is_valid(form_name, field_name)

@when('I toggle visibility of the "{field_name}" field on the "{form_name}" form')
def toggle_visibility(context, field_name, form_name):
    context.forms.toggle_field_visibility(form_name, field_name)

@then('the "{field_name}" field on the "{form_name}" form should be "{visibility}"')
def check_visibility(context, field_name, form_name, visibility):
    actual = context.forms.field_type(form_name, field_name)
    expected = "text" if visibility.lower() == "visible" else "password"
    assert actual == expected, f"Expected input type {expected!r}, got {actual!r}"

@when('I clear the "{form_name}" form')
def clear_form(context, form_name):
    context.forms.clear_form(form_name)

@then('all fields on the "{form_name}" form should be empty or unselected')
def check_form_cleared(context, form_name):
    assert context.forms.form_fields_are_empty(form_name)
