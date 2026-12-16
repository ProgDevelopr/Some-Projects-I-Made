"""23.11.2026"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

from rich.console import Console

options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)  # pylint: disable=not-callable
driver.get("https://dileksabanci.meb.k12.tr/")
title_element = [
    x.text
    for x in driver.find_elements(by=By.CLASS_NAME, value="konu-baslik")
    if x.text.strip().replace(" ", "")
]

c = Console(color_system="256")
for i, t in enumerate(title_element, start=1):
    if "dersprogram" in t.lower().replace(" ", ""):
        c.print(f"[bold #00C000]{'*':{' '}^{len(str(i))}}[/] [#F0F0F0]| {t}")
    else:
        c.print(f"[bold #2B54F6]{f'{i}':{' '}^{len(str(i))}}[/] [#F0F0F0]| {t}")

driver.quit()
