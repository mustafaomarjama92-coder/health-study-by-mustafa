def sammanfatta_data(data):
    """Räknar ut medelvärde, median, min och max."""
    variabler = ["age", "weight", "height", "systolic_bp", "cholesterol"]

    return data[variabler].agg(["mean", "median", "min", "max"]).round(2)


class HealthAnalyzer:
    """Samlar datan och analyserna på ett ställe."""

    def __init__(self, data):
        """Sparar datan som ska användas."""
        self.data = data

    def sammanfatta(self):
        """Returnerar en sammanfattning av datan."""
        return sammanfatta_data(self.data)