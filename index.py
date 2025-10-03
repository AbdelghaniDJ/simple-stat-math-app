
import sys
import math
from os import path
from PyQt5 import uic
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QMessageBox
)


class Main(QMainWindow):
    """Simple PyQt5 app to calculate Median, Mean, Mode, Variance,
       Five Number Summary, Standard Deviation
    """

    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        ui_file = path.join(path.dirname(__file__), "UI.ui")
        uic.loadUi(ui_file, self)   # Load the UI without loadUiType
        self.handle_buttons()

    def handle_buttons(self):
        self.pushButton.clicked.connect(self.get_calculation)
        self.pushButton_2.clicked.connect(self.clear)

    def clear(self):
        self.lineEdit.clear()

    def get_numbers(self):
        """Read numbers from lineEdit and return as float list"""
        numbers = self.lineEdit.text().strip().split()
        try:
            return list(map(float, filter(None, numbers)))
        except ValueError:
            QMessageBox.warning(self, "Error", "Please enter valid numbers.", QMessageBox.Ok)
            return []

    def get_calculation(self):
        numbers = self.get_numbers()
        if not numbers:
            return

        index = self.comboBox.currentIndex()

        if index == 0:  # Median
            result = self.median(numbers)
            QMessageBox.information(self, "Result", f"The Median = {result}", QMessageBox.Ok)

        elif index == 1:  # Mode
            if len(numbers) == len(set(numbers)):
                QMessageBox.information(self, "Result", "All values are unique (no mode)", QMessageBox.Ok)
            else:
                result = self.mode(numbers)
                QMessageBox.information(self, "Result", f"The Mode = {result}", QMessageBox.Ok)

        elif index == 2:  # Mean
            result = self.mean(numbers)
            QMessageBox.information(self, "Result", f"The Mean = {result}", QMessageBox.Ok)

        elif index == 3:  # Variance
            result = self.variance(numbers)
            QMessageBox.information(self, "Result", f"The Variance = {result}", QMessageBox.Ok)

        elif index == 4:  # Standard Deviation
            result = self.standard_deviation(numbers)
            QMessageBox.information(self, "Result", f"The Standard Deviation = {result}", QMessageBox.Ok)

        elif index == 5:  # Five Number Summary
            summary = self.five_number_summary(numbers)
            msg = (
                f"Min: {summary['min']}\n"
                f"Q1: {summary['q1']}\n"
                f"Median: {summary['median']}\n"
                f"Q3: {summary['q3']}\n"
                f"Max: {summary['max']}"
            )
            QMessageBox.information(self, "Five Number Summary", msg, QMessageBox.Ok)

    # ---- Math Functions ----
    def mean(self, data):
        return sum(data) / len(data)

    def median(self, data):
        data_sorted = sorted(data)
        n = len(data_sorted)
        mid = n // 2
        if n % 2 == 0:
            return (data_sorted[mid - 1] + data_sorted[mid]) / 2
        else:
            return data_sorted[mid]

    def mode(self, data):
        from collections import Counter
        counts = Counter(data)
        max_count = max(counts.values())
        return [k for k, v in counts.items() if v == max_count]

    def variance(self, data, sample=True):
        if len(data) < 2:
            return None
        m = self.mean(data)
        if sample:
            return sum((x - m) ** 2 for x in data) / (len(data) - 1)
        else:
            return sum((x - m) ** 2 for x in data) / len(data)

    def standard_deviation(self, data, sample=True):
        var = self.variance(data, sample)
        return math.sqrt(var) if var is not None else None

    def five_number_summary(self, data):
        data_sorted = sorted(data)
        n = len(data_sorted)

        q2 = self.median(data_sorted)
        q1 = self.median(data_sorted[:n // 2])
        q3 = self.median(data_sorted[(n + 1) // 2:])

        return {
            "min": min(data_sorted),
            "q1": q1,
            "median": q2,
            "q3": q3,
            "max": max(data_sorted),
        }


def main():
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
