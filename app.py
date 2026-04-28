from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)
tasks = []

HTML = """
<h1>Todo App</h1>

<form method="POST">
    <input name="task" placeholder="Enter task" required>
    <button type="submit">Add Task</button>
</form>

<ul>
{% for task in tasks %}
    <li>
        {{task}}
        <a href="/delete/{{loop.index0}}">Delete</a>
    </li>
{% endfor %}
</ul>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        task = request.form['task']
        tasks.append(task)
        return redirect('/')
    return render_template_string(HTML, tasks=tasks)

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect('/')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)