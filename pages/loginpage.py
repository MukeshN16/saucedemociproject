from playwright.sync_api import Page
from playwright.sync_api import Browser
from utils.screenshot import take_screenshot
# Import credentials from config.py
from utils.config import (
    STANDARD_USERNAME,
    VISUAL_USERNAME,
    SAUCE_PASSWORD
)

class Login:

    def __init__(self, page: Page):
        self.page = page
        self._enterusername = page.get_by_placeholder("Username")
        self._enterpasword = page.get_by_placeholder("Password")
        self._clickloginbutton = page.locator("#login-button")
        self._errormessage = page.locator("[data-test='error']")

    def enterusername(self, username):
        self._enterusername.fill(username)

    def enterpassword(self, password):
        self._enterpasword.fill(password)

    def clickloginbutton(self):
        self._clickloginbutton.click()

    def geterrormessage(self):
        return self._errormessage

    def standarduserlogin(self, username, password):
        self.enterusername(username)
        self.enterpassword(password)
        self.clickloginbutton()
        take_screenshot(self.page, "standard_user_login")

    def visualuserlogin(self, username, password):
        self.enterusername(username)
        self.enterpassword(password)
        self.clickloginbutton()
        take_screenshot(self.page, "visual_user_login")

    def invalidlogin(self, username, password):
        self.enterusername(username)
        self.enterpassword(password)
        self.clickloginbutton()
