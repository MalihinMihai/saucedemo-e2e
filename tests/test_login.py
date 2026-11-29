import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize("user,password,error",
    [("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
     (" ", "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
     ("", "", "Epic sadface: Username is required"),
     ("standard_user", "", "Epic sadface: Password is required")])
def test_login_errors(login_screen, user, password, error):
    login_screen.login(user, password)
    expect(login_screen.error_message).to_have_text(error)

