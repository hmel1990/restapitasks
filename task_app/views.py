from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework import status
from django.core.exceptions import ObjectDoesNotExist
from .models import Task
from .serializer import TaskSerializer



# Create your views here.

class TaskListView(APIView):
    def get(self, request:Request):
        tasks = Task.objects.all()
        serialized_tasks = TaskSerializer(tasks, many=True)
        return Response(serialized_tasks.data, status=status.HTTP_200_OK)


class TaskView(APIView):
    def post (self, request:Request):
        serialized_task = TaskSerializer (data = request.data)
        if serialized_task.is_valid(raise_exception=True):
           serialized_task.save()
           return Response({
                'status': status.HTTP_201_CREATED,
                "message":"Product successfuly was created",
                'data':serialized_task.data
                }, status=status.HTTP_201_CREATED)
        return Response({
            'status': status.HTTP_400_BAD_REQUEST,
            "message":"Bad Request",
            'data':serialized_task.errors
        }, status.HTTP_400_BAD_REQUEST)
    

    def get (self, request:Request, id):
        try:
            task = Task.objects.get(id=id)
            return Response({
                "status": status.HTTP_200_OK,
                "message":"Ok",
                "data":TaskSerializer(task).data
            }, status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({
                "status":status.HTTP_404_NOT_FOUND,
                "message":"Task not found",
                "data":None
            }, status.HTTP_404_NOT_FOUND)
        
class TaskEditView(APIView):
    def put (self, request:Request, id):
        try:
            task = Task.objects.get(id=id)
            serialized_task = TaskSerializer(task, data=request.data)
            if serialized_task.is_valid(raise_exception=True):
               serialized_task.save()
               return Response({
                "status": status.HTTP_200_OK,
                "message":"Ok",
                "data":serialized_task.data
                }, status.HTTP_200_OK)
            else:
                return Response({
                'status': status.HTTP_400_BAD_REQUEST,
                "message":"Bad Request",
                'data':serialized_task.errors
            }, status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({
                "status":status.HTTP_404_NOT_FOUND,
                "message":"Task not found",
                "data":None
            }, status.HTTP_404_NOT_FOUND)
    def delete(self, request: Request, id):
        try:
            task = Task.objects.get(id=id)
            task.delete()
            return Response({
                "status": status.HTTP_204_NO_CONTENT,
                "message": "Task deleted successfully",
                "data": None
            }, status=status.HTTP_204_NO_CONTENT)
    
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Task not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)
