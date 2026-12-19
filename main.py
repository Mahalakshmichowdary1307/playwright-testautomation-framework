from browser_setup import BrowserSetup
from pages.practice_page import PracticePage


class Main:

    def __init__(self):

        self.browser_setup = BrowserSetup()

    def execute(self):

        try:

            # Open browser
            page = self.browser_setup.start_browser()

            # Create PracticePage object
            practice = PracticePage(page)

            # -------------------------------
            # TEXT BOXES
            # -------------------------------

            practice.enter_name("Mahalakshmi")

            practice.enter_email("maha@gmail.com")

            practice.enter_phone("9876543210")

            practice.enter_address("Bengaluru, Karnataka")

            print("Text boxes filled successfully")

            # -------------------------------
            # GENDER
            # -------------------------------

            practice.select_gender("Female")

            practice.verify_gender("Female")

            # -------------------------------
            # DAYS
            # -------------------------------

            practice.select_day("Monday")

            practice.verify_day("Monday")

            # -------------------------------
            # DROPDOWNS
            # -------------------------------

            practice.select_country("India")

            practice.select_color("Red")

            practice.select_sorted_list("Cat")

            print("Dropdowns selected successfully")

            # -------------------------------
            # DATE PICKER 1
            # -------------------------------

            practice.select_date_picker1("12/19/2026")

            practice.verify_date_picker1("12/19/2026")

            # -------------------------------
            # DATE PICKER 2
            # -------------------------------

            practice.select_date_picker2("19/12/2026")

            practice.verify_date_picker2("19/12/2026")

            # -------------------------------
            # DATE RANGE
            # -------------------------------

            practice.select_date_range(
                "2026-12-20",
                "2026-12-25"
            )

            practice.verify_date_range(
                "2026-12-20",
                "2026-12-25"
            )

            print("\nALL TESTS EXECUTED SUCCESSFULLY!")

            page.wait_for_timeout(5000)

        finally:

            self.browser_setup.close_browser()


if __name__ == "__main__":

    obj = Main()

    obj.execute()