from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

class Captcha:
    @staticmethod
    def main():
        try:
            # Initialize WebDriver
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
            driver.implicitly_wait(20)

            # Open website
            driver.get("https://flexstudent.nu.edu.pk/Login")

            # Switch to reCAPTCHA iframe
            recaptcha_iframe = driver.find_element(By.XPATH, "//iframe[contains(@title, 'reCAPTCHA')]")
            driver.switch_to.frame(recaptcha_iframe)

            # Wait and click reCAPTCHA checkbox
            time.sleep(5)  # Matches the pattern from the Java code
            driver.find_element(By.CSS_SELECTOR, ".recaptcha-checkbox-border").click()

            # Switch back to default content
            driver.switch_to.default_content()

            # Wait for reCAPTCHA validation
            time.sleep(10)

            # Enter login credentials
            username = "xxI-xxxx"
            password = "xxxxxxxxx"

            username_field = driver.find_element(By.ID, "m_inputmask_4")  # Update ID
            password_field = driver.find_element(By.ID, "pass")  # Update ID

            username_field.send_keys(username)
            password_field.send_keys(password)

            # Submit form
            driver.find_element(By.XPATH, "//button[@type='submit']").click()

            # Wait and verify login
            time.sleep(5)
            try:
                driver.find_element(By.XPATH, "//h1[contains(text(), 'Dashboard')]")
                print("Login successful!")
            except:
                print("Login failed.")

        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            time.sleep(10)
            driver.quit()
            print("Browser closed.")

# Run the script
if __name__ == "__main__":
    Captcha.main()
