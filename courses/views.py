from django.shortcuts import render

from rest_framework.views import APIView
##APIView is the base class for creating REST APIs.
##It allows us to handle:GET,POST,DELETE,PATCH/PUT
##PUT replaces an entire resource with a completely new representation, while PATCH applies a partial update modifing only specific fiels.

from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED

from .models import CourseModel
from .serializer import CourseSerializer

from rest_framework.permissions import IsAuthenticated

class SubscribedViews(APIView):
    
    ##This is used for ALL HTTP METHODS why i am commenting this 
    # def get(self,request):
    #     course_list=CourseModel.objects.all()
    #     serializer_data=CourseSerializer(course_list,many=True)     ##many=True :It tells the serializer to loop through the colection and serialize eaach item in the list.
    #     return Response(serializer_data.data, status=HTTP_200_OK)
    def get(self, request):

        if request.user.issubscribeduser:

            course_list = CourseModel.objects.all()

        else:

            course_list = CourseModel.objects.filter(
                for_subscribed=False
            )

        serializer_data = CourseSerializer(
            course_list,
            many=True
        )

        return Response(
            serializer_data.data,
            status=HTTP_200_OK
        )
    

    
    ##For POST request
    def post(self,request):
        data = request.data
        files=request.FILES
        serializer_data = CourseSerializer(data=data)
        if serializer_data.is_valid():
            serializer_data.save()
            return Response(serializer_data.data,status=HTTP_201_CREATED)
        
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND
)



##ALREADY THIS WRITen in above and below
# class CourseViews(APIView):
#     permission_classes = [IsAuthenticated]
    # GET ALL COURSES
    # def get(self, request):

    #     course_data = CourseModel.objects.all()

    #     serializer_data = CourseSerializer(course_data, many=True)

    #     return Response(serializer_data.data, status=HTTP_200_OK)


    # CREATE COURSE
    # def post(self, request):

    #     serializer_data = CourseSerializer(
    #         data=request.data,
    #     )

        # if serializer_data.is_valid():

        #     serializer_data.save()

        #     return Response(
        #         serializer_data.data,
        #         status=HTTP_201_CREATED
        #     )

        # return Response(
        #     serializer_data.errors,
        #     status=HTTP_400_BAD_REQUEST
        # )


    # UPDATE COURSE
class CourseViews(APIView):
    permission_classes = [IsAuthenticated]
    
    def put(self, request, pk):

        try:

            course = CourseModel.objects.get(pk=pk)

        except CourseModel.DoesNotExist:

            return Response(
                {"message": "Course not found"},
                status=HTTP_404_NOT_FOUND
         )

        serializer_data = CourseSerializer(
            course,
            data=request.data
        )

        if serializer_data.is_valid():

            serializer_data.save()

            return Response(
                serializer_data.data,
                status=HTTP_200_OK
            )

        return Response(
            serializer_data.errors,
            status=HTTP_400_BAD_REQUEST
        )