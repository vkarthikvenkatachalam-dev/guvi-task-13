import unittest

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
class ActionChainsTest(unittest.TestCase):
    def test_action_chain(self):
     driver = webdriver.Edge()
     driver.get("https://jqueryui.com/droppable/")
     driver.maximize_window()
     driver.implicitly_wait(5)
     frame =driver.find_element(By.XPATH,"//iframe[@class='demo-frame']")
     driver.switch_to.frame(frame)
     source = driver.find_element(By.ID,"draggable")
     target = driver.find_element(By.ID,"droppable")
     action =ActionChains(driver)
     action.click_and_hold(source).move_to_element(target).click().perform()
     assert "Dropped!" in target.text
     driver.quit()
