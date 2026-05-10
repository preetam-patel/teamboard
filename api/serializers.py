from django.contrib.auth.models import User
from rest_framework import serializers
from .models import KBEntry


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    company_name = serializers.CharField()
    email = serializers.EmailField()
    
class KBEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = KBEntry
        fields = ["id", "question", "answer", "category"]