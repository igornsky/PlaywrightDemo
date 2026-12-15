class ContactUsPage:
    def __init__(self, page):
        self.page = page
    def navigate(self):
        self.page.goto("https://symonstorozhenko.wixsite.com/website-1/contact")
    def submit_form(self, name, address, email, phone, message):
        self.page.fill("#input_comp-kqx72xdo", "Test Testoff")
        self.page.fill("#input_comp-kqx72xdt", "12 Main str")
        self.page.fill("#input_comp-kqx72xdv1", "123@mail.com")
        self.page.fill("#input_comp-kqx72xdx", "1234567")
        self.page.fill("#input_comp-kqx72xdz2", "test message")
        self.page.click(".twJknM")

