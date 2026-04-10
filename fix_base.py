content = open('templates/base.html', 'w', encoding='utf-8')
content.write("""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Blog de Literatura</title>
    <link rel="stylesheet" href="/static/css/styles.css?v=6">
</head>
<body>

<nav class="navbar">
    <div class="nav-izquierda">
        <a href="{% url 'inicio' %}" class="nav-inicio">Inicio</a>
        <a href="{% url 'lista_autores' %}" class="nav-inicio">Autores</a>
        <a href="{% url 'lista_generos' %}" class="nav-inicio">Libros</a>
    </div>
    <div class="nav-centro">
        <span class="nav-titulo">Blog de Literatura</span>
    </div>
    <div class="nav-derecha">
        {% if user.is_authenticated %}
            <a href="{% url 'bandeja_entrada' %}" class="nav-inicio">Mensajes</a>
            <a href="{% url 'perfil' %}" class="nav-btn nav-btn-outline">{{ user.username }}</a>
            <a href="{% url 'logout' %}" class="nav-btn">Salir</a>
        {% else %}
            <a href="{% url 'login' %}" class="nav-btn">Iniciar Sesion</a>
            <a href="{% url 'registro' %}" class="nav-btn nav-btn-outline">Registrarse</a>
        {% endif %}
    </div>
</nav>

{% block content %}
{% endblock %}

</body>
</html>""")
content.close()
print('OK')