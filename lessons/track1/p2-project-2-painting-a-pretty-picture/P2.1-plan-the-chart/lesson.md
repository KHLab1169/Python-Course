# Plan the chart

Pick data you care about (temperatures, daily steps, anything you track), choose the kind of chart, and install matplotlib in a virtual environment.

## Idea

The second project draws a chart from data, using **matplotlib**, the standard plotting library. Start by choosing data you care about: daily steps, monthly spending, temperatures, test scores. Real data you know makes the project far more motivating than a made-up example, and you will notice immediately if the chart is wrong.

Then choose the right kind of chart for the question you want to answer. A **line chart** shows change over time. A **bar chart** compares categories. A **scatter plot** shows the relationship between two measurements. Getting this choice right matters more than any styling.

matplotlib is a third-party library, so install it inside a virtual environment: `python -m venv .venv`, activate it, then `pip install matplotlib`. Keep your data in a simple **CSV** file, and read it with the `csv` module so the chart can be rebuilt whenever the data changes.

## How

- Pick real data and write the question the chart should answer.
- Line chart for change over time, bar chart for comparing categories, scatter for relationships.
- `python -m venv .venv`, activate, `pip install matplotlib`.
- Store data as CSV with a header row; read it with `csv.DictReader`.
- Convert text to numbers (and dates) while reading.

## Common mistakes

**Choosing the chart before the question.** Decide what you want to show, then pick the chart type.

**Installing matplotlib globally.** Use a virtual environment so the project's packages stay separate.

**Plotting numbers that are still text.** Convert while reading, or the axis will treat them as labels.

## Key points

- Use data you care about and write down the question the chart answers.
- Line for time, bar for categories, scatter for relationships.
- Install matplotlib in a virtual environment; keep data in CSV.
- Read with `csv.DictReader`, converting values as you go.
