def test_open_google(page):
    page.goto("https://www.google.com")
    page.wait_for_timeout(2000)  # wait 2 seconds so you can see it
    assert "Google" in page.title()
    print("Test 1 Passed - Google opened")

def test_open_example(page):
    page.goto("https://example.com")
    page.wait_for_timeout(2000)  # wait 2 seconds
    assert "Example Domain" in page.content()
    print("Test 2 Passed - Example.com opened")

def test_click_link(page):
    page.goto("https://example.com")
    page.wait_for_timeout(2000)
    page.get_by_role("link", name="More information").click()
    page.wait_for_timeout(2000)  # see after click also
    assert "iana.org" in page.url
    print("Test 3 Passed - Link clicked")