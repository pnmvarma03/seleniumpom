from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/tryit.asp?filename=tryhtml_iframe")

# Switch to outer frame
driver.switch_to.frame("iframeResult")

# Now switch to inner iframe inside it
inner_frame = driver.find_element(By.TAG_NAME, "iframe")
driver.switch_to.frame(inner_frame)

# Find an element inside the inner iframe
heading = driver.find_element(By.TAG_NAME, "h1")
print("Inner frame text:", heading.text)

# Go back to outer frame
driver.switch_to.parent_frame()

# Find text in the outer frame
outer_text = driver.find_element(By.TAG_NAME, "p").text
print("Outer frame text:", outer_text)

driver.quit()
🧾 Output Example
arduino
Copy code
Inner frame text: This page is displayed in an iframe
Outer frame text: You can use the height and width attributes...
⚙️ Quick Summary
Task	Command
Switch to frame by index	driver.switch_to.frame(0)
Switch by name/id	driver.switch_to.frame("frameName")
Switch by element	driver.switch_to.frame(frame_element)
Switch back to main page	driver.switch_to.default_content()
Switch up one level	driver.switch_to.parent_frame()

Once you’re done working inside the frame:

driver.switch_to.default_content()


If you’re inside a nested frame (a frame inside another frame) and want to go one level up:

driver.switch_to.parent_frame()
for option in select.all_selected_options:
    print("Selected:", option.text)

time.sleep(3)
driver.quit()
🧩 7. Key Notes
Action	Command
Create Select object	select = Select(element)
Choose option	select.select_by_visible_text("...")
Deselect all (only for multi-select)	select.deselect_all()
Get all options	select.options
Get first selected	select.first_selected_option

💡 Tip:
If you try to use Select on an element that’s not a <select> HTML tag, Selenium will throw:

Copy code
selenium.common.exceptions.UnexpectedTagNameException
So always check that your dropdown is really a <select> element (not a custom JavaScript dropdown).

Would you like me to show you how to handle dropdowns that are NOT real <select> elements (like Amazon or Flipkart dropdowns)?

Method	Works on	Reliability
drag_and_drop()	Simple legacy drag-drop	👍 Easy, but sometimes fails
click_and_hold() ... move_to_element() ... release()	Works in some modern UIs	⚙️ More control

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

# Locate elements
source = driver.find_element(By.ID, "column-a")
target = driver.find_element(By.ID, "column-b")

# Create ActionChains instance
actions = ActionChains(driver)

# Perform drag and drop
actions.drag_and_drop(source, target).perform()

# Wait to see the result
time.sleep(3)
actions = ActionChains(driver)
actions.click_and_hold(source).move_to_element(target).release().perform()

Message: element not interactable======there is frame but directlt want to access the content then it throws this exceptions

no element located==========if we choose wrong path

there is frame but we try to access the child frame then we get no frame found

You said:
You said:
yes/

You said:
yes/
| **Exception**                                           | **Cause**                                                          | **Solution / Notes**                                                                                           |
| ------------------------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| `NoSuchElementException`                                | Element not found in DOM                                           | Check locator correctness; use `WebDriverWait` to wait for element; verify page has loaded.                    |
| `ElementNotInteractableException`                       | Element present but not interactable (hidden, disabled, offscreen) | Make element visible, enabled, or scroll into view; check CSS/display; use `ActionChains` if needed.           |
| `ElementClickInterceptedException`                      | Element is blocked by overlay/modal                                | Wait for overlay to disappear; use JavaScript click: `driver.execute_script("arguments[0].click();", element)` |
| `TimeoutException`                                      | `WebDriverWait` condition not met in given time                    | Increase wait time; check condition correctness; ensure page loads fully.                                      |
| `StaleElementReferenceException`                        | Element no longer attached to DOM (dynamic page updates)           | Re-locate element before interacting; avoid caching WebElements.                                               |
| `NoSuchFrameException`                                  | Switching to a frame that does not exist                           | Verify frame name/id; ensure frame loaded; wait before switching.                                              |
| `NoSuchWindowException`                                 | Switching to a window/tab that does not exist                      | Check window handles; ensure window/tab exists.                                                                |
| `WebDriverException`                                    | Browser/driver error (crash, not responding)                       | Check driver/browser version compatibility; restart driver.                                                    |
| `SessionNotCreatedException`                            | WebDriver cannot start browser session                             | Ensure browser and driver versions match; update ChromeDriver.                                                 |
| `InvalidSessionIdException`                             | Using a closed session                                             | Do not use driver after `driver.quit()`; start a new session.                                                  |
| `InvalidSelectorException`                              | Locator syntax is invalid                                          | Verify XPath/CSS syntax; escape special characters in XPath.                                                   |
| `MoveTargetOutOfBoundsException`                        | Mouse action outside viewport                                      | Scroll element into view; use `ActionChains`.                                                                  |
| `JavascriptException`                                   | Error in JS executed via `execute_script`                          | Verify JS syntax; ensure page context is correct.                                                              |
| `ElementNotVisibleException` (deprecated in Selenium 4) | Element hidden in viewport                                         | Use `visibility_of_element_located` or scroll into view.                                                       |
| `InvalidElementStateException`                          | Cannot interact with element (e.g., disabled input)                | Enable element or wait until it is interactable.                                                               |
print("Hello World")
n=7

for i in range(1,n+1):
    c=0
    for j in range(1,i+1):
        if i%j==0:
            c=c+1
    if c==2:
        print("prime",i)
        
        
Q1. What is Selenium?

Selenium is an open-source framework for automating web browsers. It supports multiple languages (Python, Java, C#, etc.) and browsers (Chrome, Firefox, Edge, Safari).

Q2. What are the components of Selenium?

Selenium IDE – record and playback tool.

Selenium WebDriver – programming interface for browser automation.

Selenium Grid – run tests in parallel across multiple machines/browsers.

Q3. What is the difference between Selenium 1 and Selenium 2?

Selenium 1 (Selenium RC) uses a server to communicate with browsers.

Selenium 2 introduced WebDriver, which directly controls browsers without a server.

Q4. What are locators in Selenium?

Locators help Selenium find elements on a page. Common locators:

id, name, className, tagName, linkText, partialLinkText, xpath, cssSelector.

Q5. What is the difference between find_element and find_elements?

find_element → returns a single element (throws NoSuchElementException if not found).

find_elements → returns a list of elements (empty list if not found).

2. Intermediate Questions



pytest:
fail starts with test or end with test

if we want to run only one test then we need to use is py.test test_file.py


run py.test to run script in pytest


py.test -k testcase_method_name -v (it will runs in which testdef having testcase_method_name)



py.test	Runs the pytest testing framework
-k demo_3	Runs only tests whose names match the substring demo_3
-v	Enables verbose output, showing each test name and its result


to run the test case paralelly then we need to install one package

pip install pytest-xdist


pytest -n 5( n means how many browsers need to run) --ignore=Lib --ignore=site-packages(it includes only test not the packages and libs)


pytest -m marker_name --ignore=Lib --ignore=site-packages


pytest -v -s .py (-v enable verbose output and -s is for print statment)