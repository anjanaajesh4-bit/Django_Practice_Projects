from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Student
from .serializers import StudentSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from rest_framework.permissions import IsAdminUser

from .serializers import RegisterSerializer

from .permissions import IsAdminOrReadOnly
from .permissions import RoleAndOwnerPermission



class StudentViewSet(ModelViewSet):    #modelviewset is a class that provides the default CRUD operations for a model. It is a subclass of the GenericViewSet class and the mixins classes. It provides the following actions: list, create, retrieve, update, partial_update, and destroy.
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # permission_classes = [IsAuthenticated]
    # permission_classes = [IsAdminOrReadOnly]  # Custom permission class to allow only staff users to perform write operations

    permission_classes = [RoleAndOwnerPermission]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            return Response(
                {
                    'message': 'User created successfully',
                    'username': user.username
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AdminOnlyView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        return Response({
            "message": "Welcome, staff user!"
        })
