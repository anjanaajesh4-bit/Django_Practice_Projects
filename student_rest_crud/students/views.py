from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
from .models import Student
from .serializers import StudentSerializer
from rest_framework.pagination import PageNumberPagination


class StudentListAPIView(APIView):
    
    # def post(self, request):

    #     serializer = StudentSerializer(data=request.data)

    #     if serializer.is_valid():

    #         serializer.save()

    #         return Response(serializer.data)

    #     return Response(serializer.errors)
    def post(self, request):

        is_bulk = isinstance(request.data, list)

        serializer = StudentSerializer(
        data=request.data,
        many=is_bulk
        )

        if serializer.is_valid():
            serializer.save()

        return Response(
            serializer.data,
            status=201
        )

        return Response(serializer.errors, status=400)
    # def get_all_students(self, request):

    #     students = Student.objects.all()

    #     serializer = StudentSerializer(students, many=True)

    #     return Response(serializer.data)

    # def get(self, request, student_id=None):

    #     if student_id is None:

    #         age = request.query_params.get('age')

    #     if age:
    #         students = self.get_filtered_students(request)
    #         serializer = StudentSerializer(students, many=True)
    #         return Response(serializer.data)

    #     return self.get_all_students(request)

    #     return self.get_one_student(request, student_id)
    
    # def get_student(self, student_id):
    #     return Student.objects.get(id=student_id)

    # def get_one_student(self, request, student_id):

    #     student = self.get_student(student_id)

    #     serializer = StudentSerializer(student)

    #     return Response(serializer.data)
    def put(self, request, student_id):

        student = self.get_student(student_id)

        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)
    def delete(self, request, student_id):
        student = self.get_student(student_id)

        student.delete()

        return Response({
        "message": "Student deleted successfully"
        })
    
    # def get_filtered_students(self, request):
    #     age = request.query_params.get('age')
    #     if age:
    #         students = Student.objects.filter(age=age)
    #     else:
    #         students = Student.objects.all()
    #     return students



    def get(self,request,student_id=None):
        if student_id is not None:
             student = get_object_or_404(Student,id=student_id)
             serializer = StudentSerializer(student)
             return Response(serializer.data)
        students = Student.objects.all()
        """filter students by age if age is provided in query parameters"""
        age = request.query_params.get('age')
        if age:
            students = students.filter(age=age)
        

        search = request.query_params.get('search')
        if search:
            # students = students.filter(email__icontains=search)|students.filter(name__icontains=search)
            students=students.filter(Q(name__icontains=search) & Q(email__icontains=search))

        # Ordering
        ordering = request.query_params.get('ordering')
        if ordering in ['name', '-name', 'age', '-age']:
            students = students.order_by(ordering)

        # serializer = StudentSerializer(students,many=True)
        # return Response(serializer.data)

        # Divide results into pages
        paginator = PageNumberPagination()
        paginator.page_size = 25

        page = paginator.paginate_queryset(
        students, request, view=self
        )
        # Convert the current page into JSON
        serializer = StudentSerializer(page, many=True)
        #  Return paginated JSON
        return paginator.get_paginated_response(serializer.data)
