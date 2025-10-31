
from playwright.sync_api import sync_playwright
import time

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("http://localhost:8000")
    print("Page loaded")
    page.get_by_label("Probar la app como:").select_option("Student")
    print("Selected role")
    page.click("text=Iniciar sesión con Microsoft")
    print("Clicked login")
    page.wait_for_selector("text=Nueva Reserva")
    page.click("text=Nueva Reserva")
    print("Clicked new reservation")
    page.wait_for_selector("text=CÁMARA BLACK MAGIC POCKET 6K")
    page.click("text=CÁMARA BLACK MAGIC POCKET 6K")
    print("Clicked equipment")
    page.screenshot(path="jules-scratch/verification/verification.png")
    print("Screenshot taken")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
