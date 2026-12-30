
from locators.locators import ConstructorPageLocators

# Переход к разделу «Булки»:


class TestConstructorSection:
    def test_constructor_switch_to_buns_tab(self, driver):
        driver.find_element(
            *ConstructorPageLocators.SAUSES_SECTION_XPATH).click()
        driver.find_element(
            *ConstructorPageLocators.BUNS_SECTION_XPATH).click()

        assert 'tab_tab_type_current' in driver.find_element(
            *ConstructorPageLocators.BUNS_SECTION_XPATH).get_attribute('class')

    # Переход к разделу «Соусы»:

    def test_constructor_switch_to_sauces_tab(self, driver):
        driver.find_element(
            *ConstructorPageLocators.SAUSES_SECTION_XPATH).click()

        assert 'tab_tab_type_current' in driver.find_element(
            *ConstructorPageLocators.SAUSES_SECTION_XPATH).get_attribute('class')

    # Переход к разделу «Начинки»:
    def test_constructor_switch_to_fillings_tab(self, driver):
        driver.find_element(
            *ConstructorPageLocators.FILLINGS_SECTION_XPATH).click()

        assert 'tab_tab_type_current' in driver.find_element(
            *ConstructorPageLocators.FILLINGS_SECTION_XPATH).get_attribute('class')
