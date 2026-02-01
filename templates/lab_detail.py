{% extends "base.html" %}
{% block content %}
<h2>{{ lab.name }}</h2>
<p>{{ lab.description }}</p>
<p>Difficulty: {{ lab.difficulty }}</p>
<p>Points: {{ lab.points }}</p>

<a href="{{ url_for('labs.download_lab', filename=lab.zip_filename) }}">
    Download Lab
</a>
{% endblock %}