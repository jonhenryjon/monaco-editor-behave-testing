from behave import given, then, when
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def _selector_for_editor(editor_id):
    return f"#{editor_id} .monaco-editor"


def _selector_for_textarea(editor_id):
    return f"#{editor_id} textarea.inputarea"


def _wait_for_editor(context, editor_id):
    wait = WebDriverWait(context.driver, 20)
    wait.until(EC.presence_of_element_located((By.ID, editor_id)))
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, _selector_for_editor(editor_id))))
    return wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, _selector_for_textarea(editor_id)))
    )


def _normalize_text(value):
    return value.replace("\r\n", "\n").replace("\xa0", " ").strip()


@given("I open the Monaco editor page")
def step_open_editor_page(context):
    context.driver.get(context.app_url)
    _wait_for_editor(context, "editor-1")


@when('I insert the following text into editor "{editor_id}"')
def step_insert_text_into_editor(context, editor_id):
    inputarea = _wait_for_editor(context, editor_id)
    editor = context.driver.find_element(By.CSS_SELECTOR, _selector_for_editor(editor_id))

    editor.click()
    inputarea.send_keys(Keys.COMMAND + "a")
    inputarea.send_keys(context.text)


@then('editor "{editor_id}" should contain')
def step_editor_should_contain(context, editor_id):
    _wait_for_editor(context, editor_id)
    expected = _normalize_text(context.text)

    WebDriverWait(context.driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, editor_id), expected)
    )

    actual = _normalize_text(context.driver.find_element(By.ID, editor_id).text)
    assert expected in actual, f'Expected editor "{editor_id}" to contain:\n{expected}\n\nActual:\n{actual}'
