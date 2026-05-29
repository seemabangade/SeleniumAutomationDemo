from selenium.webdriver.common.by import By

from pageObjects.checkout_confirmation import Checkout_Confirmation
from utils.browserUtils import browserUtils


class ShopPage(browserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.XPATH, "//a[contains(@href,'shop')]")
        self.product_cart = (By.XPATH, "//div[@class='card h-100']")
        self.checkout_button = (By.CSS_SELECTOR, "a[class*='btn-primary']")


    def add_product_to_cart(self,product_name):
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_cart)
        print(products)
        # #
        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            print(productName)
            if productName == "Blackberry":
                product.find_element(By.XPATH, "div/button").click()
                print('clicked on blackberry')

    def go_to_cart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        return checkout_confirmation