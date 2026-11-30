"""Selenium tarayıcı testleri: gerçek kullanıcı akışlarını denetler.

Her test metodu yalnızca self alır; pytest fixture parametresi eklenmez.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page_shows_form_and_guidance(self):
        self.browser.get(self.base_url + "/")

        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        self.assertEqual(heading.text, "Öğrenci Sorgulama")

        student_input = self.browser.find_element(By.ID, "student-no")
        self.assertEqual(student_input.get_attribute("name"), "student_no")
        self.assertEqual(student_input.get_attribute("value"), "")
        self.assertTrue(self.browser.find_element(By.ID, "search-button").is_displayed())

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")

        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def search(self, student_no):
        """Numara alanını doldurup aramayı gönderir ve yeni sayfayı bekler."""
        old_page = self.browser.find_element(By.TAG_NAME, "html")
        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.clear()
        student_input.send_keys(student_no)
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(old_page))
        self.wait.until(
            lambda browser: browser.execute_script("return document.readyState")
            == "complete"
        )
        self.wait.until(EC.presence_of_element_located((By.ID, "search-message")))

    def test_s2_user_finds_student_from_initial_page(self):
        self.browser.get(self.base_url + "/")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

        self.search("20260001")

        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu."
        )
        self.assertTrue(self.browser.find_element(By.ID, "student-result").is_displayed())
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260001"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz"
        )

    def test_s4_user_sees_not_found_for_unknown_number(self):
        self.browser.get(self.base_url + "/")

        self.search("99999999")

        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulunamadı."
        )
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def assert_shown_student(self, student_no, full_name):
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu."
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, student_no
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, full_name
        )

    def test_e1_user_finds_student_with_surrounding_spaces(self):
        self.browser.get(self.base_url + "/")

        self.search("  20260002  ")

        self.assert_shown_student("20260002", "Ege Kaya")

    def test_s7_consecutive_queries_update_result_in_same_flow(self):
        self.browser.get(self.base_url + "/")

        self.search("20260001")
        self.assert_shown_student("20260001", "Ada Deniz")

        self.search("20260002")
        self.assert_shown_student("20260002", "Ege Kaya")

        self.search("99999999")
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulunamadı."
        )
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])
