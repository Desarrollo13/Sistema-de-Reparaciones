def roles_usuario(request):
    if not request.user.is_authenticated:
        return {}

    return {
        "es_tecnico": request.user.groups.filter(name="Tecnicos").exists(),
        "es_recepcion": request.user.groups.filter(name="Recepcion").exists(),
    }