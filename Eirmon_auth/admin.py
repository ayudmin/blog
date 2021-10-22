from django.contrib import admin
from .models import Plan, EirmonMembership, UserProfile, Agent

admin.site.register(Plan)
admin.site.register(Agent)
admin.site.register(EirmonMembership)
admin.site.register(UserProfile)
