from rest_framework import generics, permissions, serializers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Resume, Education, Experience, Skill
from .serializers import (
    UserSerializer, ResumeSerializer, EducationSerializer,
    ExperienceSerializer, SkillSerializer
)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []


class LoginView(generics.GenericAPIView):
    serializer_class = UserSerializer

    def post(self, request):
        from django.contrib.auth import authenticate

        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password")
        )

        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
            })

        return Response({"error": "Invalid credentials"}, status=401)

class ResumeListCreateView(generics.ListCreateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ResumeDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

class EducationListCreate(generics.ListCreateAPIView):
    serializer_class = EducationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Education.objects.filter(resume_id=self.kwargs['resume_id'])

    def perform_create(self, serializer):
        resume = Resume.objects.filter(
            id=self.kwargs['resume_id'],
            user=self.request.user
        ).first()

        if not resume:
            raise serializers.ValidationError("Invalid resume ID or permission denied.")

        serializer.save(resume=resume)

class ExperienceListCreate(generics.ListCreateAPIView):
    serializer_class = ExperienceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Experience.objects.filter(resume_id=self.kwargs['resume_id'])

    def perform_create(self, serializer):
        resume = Resume.objects.filter(
            id=self.kwargs['resume_id'],
            user=self.request.user).first()

        if not resume:
            raise serializers.ValidationError("Invalid resume ID or permission denied.")

        serializer.save(resume=resume)


class SkillListCreate(generics.ListCreateAPIView):
    serializer_class = SkillSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Skill.objects.filter(resume_id=self.kwargs['resume_id'])

    def perform_create(self, serializer):
        resume = Resume.objects.filter(id=self.kwargs['resume_id'], user=self.request.user).first()

        if not resume:
            raise serializers.ValidationError("Invalid resume ID or permission denied.")

        serializer.save(resume=resume)


