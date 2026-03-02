def usuario_roles(request):
    if request.user.is_authenticated:
        return {
            'es_tecnico': request.user.groups.filter(name='Tecnicos').exists(),
            'es_recepcion': request.user.groups.filter(name='Recepcion').exists(),
            'es_admin': request.user.is_superuser,
        }
    return {}