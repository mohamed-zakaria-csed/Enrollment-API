from rest_framework import serializers
from .models import Member
from program_api.serializers import ProgramSerializer # تم التعديل: يستخدم program_api

class MemberSerializer(serializers.ModelSerializer):
    enrolled_programs = ProgramSerializer(many=True, read_only=True)
    age = serializers.SerializerMethodField()

    class Meta:
        model = Member
        fields = ['id', 'full_name', 'date_of_birth', 'age', 'profile_picture', 'enrolled_programs']
        read_only_fields = ['age', 'enrolled_programs']
    
    def get_age(self, obj):
        return obj.calculate_age()