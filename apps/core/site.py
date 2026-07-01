from django.contrib import admin


class AllInAdminSite(admin.AdminSite):
    site_header = 'Django All-In Admin'
    site_title = 'Django All-In'
    index_title = 'Feature Dashboard'


site = AllInAdminSite(name='allin_admin')
