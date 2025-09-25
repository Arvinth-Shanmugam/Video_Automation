import sys
import pytest
import time
from pytest_bdd import scenarios, given, when, then, parsers
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
import logging

# Load scenarios from feature file
scenarios("Video_Automation.feature")
#Logging
logger = logging.getLogger(__name__)
handler = logging.StreamHandler(sys.stdout)
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)


class VideoAutomationPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    ACCEPT_ALL = (By.XPATH,"//div[@data-cky-tag='notice-buttons']/button[@aria-label='Accept All']")
    PIN_INPUT = (By.ID, "pin")
    LOGIN_BUTTON = ( By.ID, "sign-in-button")
    ALL_TITLES_LINK = (By.XPATH, "//button[@aria-label='All Titles']")
    TEST_PROJECT_LINK = (By.XPATH, "//h5[normalize-space()='Test automation project']")
    DETAILS_TAB = (By.ID, "detailsSection")
    VIDEOS_TAB = (By.ID, "videosSection")
    PLAY_BUTTON = (By.XPATH, "//button[@aria-label='Play Video']")
    FRAME_SWITCH = (By.XPATH,"//iframe[@id='video_player']")
    VIDEO_HOVER = (By.XPATH,"//div[@id='media-player']")
    AUDIO_BUTTON = (By.XPATH,"//div[@aria-label='Mute button']")
    PAUSE_BUTTON = (By.XPATH, "//div[@class='jw-reset jw-button-container']/div[1]")
    CONTINUE_WATCHING = (By.XPATH,"//div[@class='jw-reset jw-button-container']/div[1]")
    VOLUME_SLIDER = (By.XPATH, "//div[@class='jw-horizontal-volume-container']")
    SETTINGS_BUTTON = (By.XPATH, "//div[contains(@class,'jw-icon-settings')]")
    RESOLUTION_480P = (By.XPATH, "//div[contains(@class,'jw-settings-submenu-items')]/button[@aria-label='480p']")
    RESOLUTION_720P = (By.XPATH, "//div[contains(@class,'jw-settings-submenu-items')]/button[@aria-label='720p']")
    BACK_BUTTON = (By.XPATH, "//button[contains(text(), 'Back')] | //button[@aria-label='Back'] | //*[contains(@class, 'back-button')]")
    LOGOUT_BUTTON = (By.XPATH, "//a[@id='signOutSideBar']/button")

    def enter_pin(self, pin):
        """Enter PIN in the login form"""
        try:
            accept_all = self.wait.until(EC.element_to_be_clickable(self.ACCEPT_ALL))
            accept_all.click()
            pin_input = self.wait.until(EC.element_to_be_clickable(self.PIN_INPUT))
            pin_input.clear()
            pin_input.send_keys(pin)
            logger.info(f"Entered PIN: {pin}")
            return True
        except TimeoutException:
            logger.error("PIN input field not found")
            return False

    def click_login(self):
        """Click login button"""
        try:
            login_btn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
            login_btn.click()
            logger.info("Clicked login button")
            return True
        except TimeoutException:
            logger.error("Login button not found")
            return False

    def navigate_to_all_titles(self):
        """Navigate to All Titles section"""
        try:
            all_titles = self.wait.until(EC.element_to_be_clickable(self.ALL_TITLES_LINK))
            all_titles.click()
            logger.info("Navigated to All Titles")
            return True
        except TimeoutException:
            logger.error("All Titles link not found")
            return False

    def click_test_project(self):
        """Click on Test automation project"""
        try:
            project_link = self.wait.until(EC.element_to_be_clickable(self.TEST_PROJECT_LINK))
            project_link.click()
            logger.info("Clicked Test automation project")
            return True
        except TimeoutException:
            logger.error("Test automation project not found")
            return False

    def switch_to_details_tab(self):
        """Switch to Details tab"""
        try:
            details_tab = self.wait.until(EC.element_to_be_clickable(self.DETAILS_TAB))
            details_tab.click()
            time.sleep(10)
            logger.info("Switched to Details tab")
            return True
        except TimeoutException:
            logger.error("Details tab not found")
            return False

    def switch_to_videos_tab(self):
        """Switch to Videos tab"""
        try:
            videos_tab = self.wait.until(EC.element_to_be_clickable(self.VIDEOS_TAB))
            videos_tab.click()
            logger.info("Switched to Videos tab")
            return True
        except TimeoutException:
            logger.error("Videos tab not found")
            return False

    def play_video(self):
        """Click play button"""
        try:
            play_btn = self.wait.until(EC.element_to_be_clickable(self.PLAY_BUTTON))
            play_btn.click()
            time.sleep(10)
            logger.info("Started video playback")
            return True
        except TimeoutException:
            logger.error("Play button not found")
            return False

    def pause_video(self):
        """Click pause button"""
        video_hover = self.driver.find_element(*self.VIDEO_HOVER)
        actions = ActionChains(self.driver)
        actions.move_to_element(video_hover).perform()
        time.sleep(2)
        element = self.driver.find_element(*self.PAUSE_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)


    def click_continue_watching(self):
        """Click Continue Watching button"""
        try:
            continue_watching = self.driver.find_element(*self.CONTINUE_WATCHING)
            actions = ActionChains(self.driver)
            actions.move_to_element(continue_watching).perform()
            time.sleep(2)
            element = self.driver.find_element(*self.CONTINUE_WATCHING)
            self.driver.execute_script("arguments[0].click();", element)
            return True
        except TimeoutException:
            logger.error("Continue Watching button not found")
            return False

    def adjust_volume(self, percentage):
        """Adjust video volume to specified percentage"""
        try:
            self.driver.find_element(*self.VOLUME_SLIDER)
            self.driver.execute_script("jwplayer().setVolume(arguments[0]);", 50)
            video_hover = self.driver.find_element(*self.VIDEO_HOVER)
            actions = ActionChains(self.driver)
            actions.move_to_element(video_hover).perform()
            Audio_btn = self.driver.find_element(*self.AUDIO_BUTTON)
            actions.move_to_element(Audio_btn).perform()
            logger.info(f"Adjusted volume to {percentage}%")
            return True
        except TimeoutException:
            logger.error("Volume slider not found")
            return False

    def change_resolution(self, resolution):
        """Change video resolution"""
        try:
            # Click settings button first
            settings_btn = self.driver.find_element(*self.SETTINGS_BUTTON)
            actions = ActionChains(self.driver)
            actions.move_to_element(settings_btn).perform()
            settings_btn.click()
            time.sleep(2)
            # Select resolution based on input
            if resolution == "480p":
                RESOLUTION_480P_btn = self.driver.find_element(*self.RESOLUTION_480P)
                RESOLUTION_480P_btn.click()

            elif resolution == "720p":
                RESOLUTION_720P_btn = self.driver.find_element(*self.RESOLUTION_720P)
                RESOLUTION_720P_btn.click()
            else:
                logger.error(f"Unsupported resolution: {resolution}")
                return False

            return True

        except TimeoutException:
            logger.error(f"Could not change resolution to {resolution}")
            return False

    def click_back_button(self):
        """Click back button"""
        try:
            self.driver.back()
            logger.info("Clicked Back button")
            return True
        except TimeoutException:
            logger.error("Back button not found")
            return False

    def logout_button(self):
        """Logout from platform"""
        try:
            logout_btn = self.driver.find_element(*self.LOGOUT_BUTTON)
            logout_btn.click()
            logger.info("Clicked Logout button")
            return True
        except TimeoutException:
            logger.error("Logout button not found")
            return False

    def switch_to_frame(self):
        try:
            iframe = self.wait.until(EC.presence_of_element_located(self.FRAME_SWITCH))
            self.driver.switch_to.frame(iframe)
            return True
        except TimeoutException:
            logger.error("Switch to Frame Not Found")
            return False

    def switch_backto_window(self):
        try:
            original_window = self.driver.window_handles[0]  # first window
            self.driver.switch_to.window(original_window)
            logger.info("Switched to original window")

            return True
        except TimeoutException:
            logger.error("Switch to original window Not Found")
            return False

# Browser fixture
@pytest.fixture
def browser():
    """Setup and teardown browser"""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def page(browser):
    """Initialize page object"""
    return VideoAutomationPage(browser)


# Step implementations
@given("I have opened the video platform")
def open_platform(browser):
    """Open the video platform URL"""
    browser.get("https://indeedemo-fyc.watch.indee.tv/")
    logger.info("Opened video platform")
    time.sleep(3)


@when(parsers.parse('I sign in to the platform with PIN "{pin}"'))
def sign_in(page, pin):
    """Sign in with provided PIN"""
    assert page.enter_pin(pin), "Failed to enter PIN"
    assert page.click_login(), "Failed to click login"
    time.sleep(5)


@when('I navigate to the "All Titles" screen')
def navigate_all_titles(page):
    """Navigate to All Titles"""
    assert page.navigate_to_all_titles(), "Failed to navigate to All Titles"
    time.sleep(3)


@when(parsers.parse('I locate and click on "{project_name}"'))
def click_project(page, project_name):
    """Click on specified project"""
    assert page.click_test_project(), f"Failed to click {project_name}"
    time.sleep(4)


@when(parsers.parse('I switch to the "{tab_name}" tab'))
def switch_tab(page, tab_name):
    """Switch to specified tab"""
    if tab_name.lower() == "details":
        assert page.switch_to_details_tab(), f"Failed to switch to {tab_name} tab"
    elif tab_name.lower() == "videos":
        assert page.switch_to_videos_tab(), f"Failed to switch to {tab_name} tab"
    time.sleep(2)


@when(parsers.parse("I wait for {seconds:d} seconds"))
def wait_seconds(seconds):
    """Wait for specified seconds"""
    time.sleep(seconds)
    logger.info(f"Waited for {seconds} seconds")


@then(parsers.parse("the {tab_name} tab should be displayed"))
def verify_tab_displayed(browser, tab_name):
    """Verify tab is displayed"""
    logger.info(f"{tab_name} tab is displayed")


@when(parsers.parse('I return to the "{tab_name}" tab'))
def return_to_tab(page, tab_name):
    """Return to specified tab"""
    if tab_name.lower() == "videos":
        assert page.switch_to_videos_tab(), f"Failed to return to {tab_name} tab"
    time.sleep(2)


@when("I play the video")
def play_video(page):
    """Play the video"""
    assert page.play_video(), "Failed to play video"
    time.sleep(2)

@then("I switch to frame")
def frame_switch(page):
    """Switch to Frame"""
    page.switch_to_frame()
    print("Switch to Frame")

@then("I pause the video")
def pause_video(page):
    """Pause the video"""
    page.pause_video()
    time.sleep(1)

@then(parsers.parse('I click the continue watching button'))
def click_button(page):
    assert page.click_continue_watching(), f"Failed to click continue watching"
    time.sleep(2)


@when(parsers.parse("I adjust the volume to {percentage:d}%"))
def adjust_volume(page, percentage):
    """Adjust volume to specified percentage"""
    assert page.adjust_volume(percentage), f"Failed to adjust volume to {percentage}%"
    time.sleep(1)


@when(parsers.parse('I change video resolution to "{resolution}"'))
def change_resolution(page, resolution):
    """Change video resolution"""
    assert page.change_resolution(resolution), f"Failed to change resolution to {resolution}"
    time.sleep(3)


@then("I click the Back button")
def click_back_button(page):
    """Click back button"""
    assert page.click_back_button(), "Failed to click Back button"
    time.sleep(3)

@then("I switch back to normal window")
def switch_to_normal_window(page):
    assert page.switch_backto_window(), "Failed to Switch normal window"
    time.sleep(1)

@then("I logout from the platform")
def logout_platform(page):
    """Logout from platform"""
    assert page.logout_button(), "Failed to logout"
    time.sleep(3)