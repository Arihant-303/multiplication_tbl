from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Multiplication Table Generator version 2</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 40px; }
      table { border-collapse: collapse; margin-top: 20px; }
      th, td { border: 1px solid #ccc; padding: 8px; text-align: center; }
      input[type=number] { width: 60px; }
    </style>
  </head>
  <body>
    <h1>Multiplication Table Generator</h1>
    <form method="post">
      <label for="number">Enter a number:</label>
      <input type="number" id="number" name="number" required>
      <button type="submit">Generate</button>
    </form>
    {% if table %}
      <h2>Multiplication Table for {{ number }}</h2>
      <table>
        <tr><th>Multiplier</th><th>Result</th></tr>
        {% for i, result in table %}
          <tr><td>{{ i }}</td><td>{{ result }}</td></tr>
        {% endfor %}
      </table>
    {% endif %}
  </body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def multiplication_table():
    table = None
    number = None
    if request.method == 'POST':
        try:
            number = int(request.form['number'])
            table = [(i, number * i) for i in range(1, 11)]
        except (ValueError, KeyError):
            table = None
    return render_template_string(HTML_TEMPLATE, table=table, number=number)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0",debug=True)

