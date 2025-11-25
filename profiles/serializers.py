from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Resume, Education, Experience, Skill


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class EducationSerializer(serializers.ModelSerializer):
    resume = serializers.ReadOnlyField(source='resume.id')   
    class Meta:
        model = Education
        fields = "__all__"


class ExperienceSerializer(serializers.ModelSerializer):
    resume = serializers.ReadOnlyField(source='resume.id')  

    class Meta:
        model = Experience
        fields = "__all__"

class SkillSerializer(serializers.ModelSerializer):
    resume = serializers.ReadOnlyField(source='resume.id')  

    class Meta:
        model = Skill
        fields = "__all__"


class ResumeSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.id')  

    education = EducationSerializer(many=True, read_only=True)
    experience = ExperienceSerializer(many=True, read_only=True)
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Resume
        fields = "__all__"