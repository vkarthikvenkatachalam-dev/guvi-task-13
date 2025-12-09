import unittest

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

class ActionTest(unittest.TestCase):
 def test_no_action(self):
      driver = webdriver.Edge()
      driver.get("https://jqueryui.com/droppable/")
      driver.maximize_window()
      driver.implicitly_wait(5)
      frame = driver.find_element(By.XPATH, "//iframe[@class='demo-frame']")
      driver.switch_to.frame(frame)
      source = driver.find_element(By.ID,"draggable")
      target = driver.find_element(By.ID,"droppable")
      if ActionChains(driver).drag_and_drop(target,source).perform():
        print("not moved:")
      raise Exception("not moved:")
