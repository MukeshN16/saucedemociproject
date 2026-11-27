from playwright.sync_api import Browser
from playwright.sync_api import Page


from pages.loginpage import Login
from pages.plppage import PLP
from utils.config import STANDARD_USERNAME, SAUCE_PASSWORD

from utils.config import (
    STANDARD_USERNAME,
    VISUAL_USERNAME,
    SAUCE_PASSWORD,
    INVALID_LOGIN_DATA
)


def test_login_standarduser(startsaucedemo):
    login = Login(startsaucedemo)
    login.standarduserlogin(STANDARD_USERNAME, SAUCE_PASSWORD)

    plp = PLP(startsaucedemo)
    plp.plptitlevalidation()


def test_login_visualuser(startsaucedemo):
    login = Login(startsaucedemo)
    login.visualuserlogin(VISUAL_USERNAME, SAUCE_PASSWORD)

    plp = PLP(startsaucedemo)
    plp.plptitlevalidation()


def test_invalid_login(startsaucedemo):
    login = Login(startsaucedemo)

    for data in INVALID_LOGIN_DATA["invalid_login"]:

        login.invalidlogin(data["username"],data["password"])
