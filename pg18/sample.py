
from playwright.sync_api import sync_playwright
import csv

# Step 1: Create a simple test registration page
html = """
<html>
<body>
<h2>Registration Form</h2>

<form id="registerForm">

<input id="email" type="email" placeholder="Email" required>

<input id="password" type="password" placeholder="Password" required minlength="8">

<input id="phone" type="text" placeholder="Phone" required pattern="[0-9]{10}">

<button type="submit">Register</button>

</form>

<p id="message"></p>

<script>
document.getElementById("registerForm").addEventListener("submit", function(event) {

    event.preventDefault();

    document.getElementById("message").innerText = "Registration Successful!";

});
</script>

</body>
</html>
"""

# Step 2: Prepare test cases
test_cases = [
    {
        "name": "Valid registration",
        "email": "anu@example.com",
        "password": "Password123",
        "phone": "9876543210",
        "expected": "PASS"
    },
    {
        "name": "Invalid email",
        "email": "anu",
        "password": "Password123",
        "phone": "9876543210",
        "expected": "FAIL"
    },
    {
        "name": "Empty email",
        "email": "",
        "password": "Password123",
        "phone": "9876543210",
        "expected": "FAIL"
    },
    {
        "name": "Short password",
        "email": "anu@example.com",
        "password": "123",
        "phone": "9876543210",
        "expected": "FAIL"
    },
    {
        "name": "Invalid phone",
        "email": "anu@example.com",
        "password": "Password123",
        "phone": "abc",
        "expected": "FAIL"
    }
]

results = []

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    for test in test_cases:

        # Step 3: Open test page
        page.set_content(html)

        # Step 4: Fill form
        page.locator("#email").fill(test["email"])
        page.locator("#password").fill(test["password"])
        page.locator("#phone").fill(test["phone"])

        # Step 5: Submit form
        page.locator("button").click()

        # Step 6: Check validation result
        message = page.locator("#message").inner_text()

        if test["expected"] == "PASS":
            actual = "PASS" if message == "Registration Successful!" else "FAIL"

        else:
            actual = "PASS" if message == "" else "FAIL"

        print(test["name"], ":", actual)

        results.append({
            "Test Case": test["name"],
            "Expected": test["expected"],
            "Actual": actual,
            "Result": "PASS" if actual == test["expected"] else "FAIL"
        })

    browser.close()

# Step 7: Generate test report
with open("test_report.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["Test Case", "Expected", "Actual", "Result"]
    )

    writer.writeheader()
    writer.writerows(results)

print("\nTest report saved successfully!")
