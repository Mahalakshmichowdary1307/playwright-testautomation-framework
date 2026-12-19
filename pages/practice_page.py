class PracticePage:

    def __init__(self, page):

        self.page = page

        # Text fields
        self.name = page.locator("#name")
        self.email = page.locator("#email")
        self.phone = page.locator("#phone")
        self.address = page.locator("#textarea")

    # -------------------------------
    # TEXT BOXES
    # -------------------------------

    def enter_name(self, name):
        self.name.fill(name)

    def enter_email(self, email):
        self.email.fill(email)

    def enter_phone(self, phone):
        self.phone.fill(phone)

    def enter_address(self, address):
        self.address.fill(address)

    # -------------------------------
    # GENDER
    # -------------------------------

    def select_gender(self, gender):
        self.page.get_by_label(gender).check()

    def verify_gender(self, gender):
        assert self.page.get_by_label(gender).is_checked()
        print("Gender verified:", gender)

    # -------------------------------
    # DAYS
    # -------------------------------

    def select_day(self, day):
        self.page.get_by_label(day).check()

    def verify_day(self, day):
        assert self.page.get_by_label(day).is_checked()
        print("Day verified:", day)

    # -------------------------------
    # COUNTRY DROPDOWN
    # -------------------------------

    def select_country(self, country):
        self.page.locator("#country").select_option(label=country)

    # -------------------------------
    # COLORS DROPDOWN
    # -------------------------------

    def select_color(self, color):
        self.page.locator("#colors").select_option(label=color)

    # -------------------------------
    # SORTED LIST
    # -------------------------------

    def select_sorted_list(self, item):
        self.page.locator("#animals").select_option(label=item)

    # -------------------------------
    # DATE PICKER 1
    # -------------------------------

    def select_date_picker1(self, date):

        self.page.locator("#datepicker").fill(date)

        print("Date Picker 1 selected:", date)

    def verify_date_picker1(self, expected_date):

        actual_date = self.page.locator("#datepicker").input_value()

        print("Date Picker 1 value:", actual_date)

        assert actual_date == expected_date

    # -------------------------------
    
    # -------------------------------
    # DATE PICKER 2
    # -------------------------------

    def select_date_picker2(self, date):

        day, month, year = date.split("/")

        # Open calendar
        self.page.locator("#txtDate").click()

        # Month names
        month_names = {
            "01": "Jan",
            "02": "Feb",
            "03": "Mar",
            "04": "Apr",
            "05": "May",
            "06": "Jun",
            "07": "Jul",
            "08": "Aug",
            "09": "Sep",
            "10": "Oct",
            "11": "Nov",
            "12": "Dec"
        }

        # Select month using CLASS
        self.page.locator(
            "select.ui-datepicker-month"
        ).select_option(label=month_names[month])

        # Select year using CLASS
        self.page.locator(
            "select.ui-datepicker-year"
        ).select_option(label=year)

        # Select day from the calendar
        self.page.locator(
            "#ui-datepicker-div "
            ".ui-datepicker-calendar "
            "td:not(.ui-datepicker-other-month) a"
        ).get_by_text(
            str(int(day)), exact=True
        ).click()

        print("Date Picker 2 selected:", date)

    def verify_date_picker2(self, expected_date):

        actual_date = self.page.locator(
            "#txtDate"
        ).input_value()

        print("Date Picker 2 value:", actual_date)

        assert actual_date == expected_date, (
            f"Expected {expected_date}, but got {actual_date}"
        )
        
    # -------------------------------
    # DATE RANGE PICKER
    # -------------------------------

    def select_date_range(self, start_date, end_date):

        self.page.locator("#start-date").fill(start_date)

        self.page.locator("#end-date").fill(end_date)

        print("Start Date selected:", start_date)

        print("End Date selected:", end_date)

    def verify_date_range(self, expected_start, expected_end):

        actual_start = self.page.locator(
            "#start-date"
        ).input_value()

        actual_end = self.page.locator(
            "#end-date"
        ).input_value()

        print("Verified Start Date:", actual_start)

        print("Verified End Date:", actual_end)

        assert actual_start == expected_start

        assert actual_end == expected_end

