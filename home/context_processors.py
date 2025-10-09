from django.contrib.admin.models import LogEntry
from django.contrib.contenttypes.models import ContentType

def recent_admin_actions(request):
    if request.user.is_staff:
        logs = LogEntry.objects.select_related('content_type', 'user').order_by('-action_time')[:10]
        return {'recent_admin_logs': logs}
    return {} 