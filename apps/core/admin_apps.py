from django.contrib.admin.apps import AdminConfig


class AllInAdminConfig(AdminConfig):
    default_site = 'apps.core.site.AllInAdminSite'
