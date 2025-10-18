from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("file:///app/index.html", timeout=60000)

    # Login as teacher
    page.fill("#login-email", "priya@teacher.com")
    page.fill("#login-password", "password")
    page.click("#login-form button")
    time.sleep(1)

    # Navigate to teacher dashboard
    page.click("#my-dashboard-link")
    time.sleep(1)

    # Create a new course
    page.click("text=Create Course")
    time.sleep(1)
    page.fill("#course-title", "Test Course")
    page.fill("#course-description", "This is a test course.")
    page.fill("#course-duration", "10 hrs")
    page.click("#create-course-form button")
    time.sleep(1)

    # Create a new assignment
    page.click("text=Create Assignment")
    time.sleep(1)
    page.fill("#assignment-title", "Test Assignment")
    page.fill("#assignment-due-date", "2025-12-31")
    page.click("#create-assignment-form button")
    time.sleep(1)

    # Logout
    page.click("text=Logout")
    time.sleep(1)

    # Login as student
    page.click("text=Login") #This will open the modal
    time.sleep(1)
    page.fill("#login-email", "Venky@student.com")
    page.fill("#login-password", "password")
    page.click("#login-form button")
    time.sleep(2) #give time for dashboard to render

    # Navigate to student dashboard
    page.click("#my-dashboard-link")
    time.sleep(1)

    # Check for notification
    page.click("#notifications-area button")
    time.sleep(1)

    page.screenshot(path="jules-scratch/verification/features_screenshot.png")
    browser.close()