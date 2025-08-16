# from django.shortcuts import render
# from django.http.response import JsonResponse
# from todo.models import Task
# from todo.serializers import TaskSerializer
# from rest_framework import  status, filters
# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status



# # Create your views here.

# def no_rest_no_model(request):


#     task = [
#         {
#             'id': 1,
#             'title': 'Task 1',
#             'description': 'Description 1',
#             'completed': False
#         },
#         {
#             'id': 2,
#             'title': 'Task 2',
#             'description': 'Description 2',
#             'completed': True
#         }
#     ]


#     return JsonResponse(task, safe=False)


# def no_rest_with_model(request):
#     data =Task.objects.all()

#     response = {
#         "Task":list(data.values('id', 'title', 'description', 'completed'))
#     }
#     return JsonResponse(response)




# @api_view(['GET', 'POST'])
# def rest_with_model(request):
#     if request.method == 'GET':
#         tasks = Task.objects.all()
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)

#     elif request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# @api_view(['GET', 'PUT', 'DELETE'])
# def task_detail(request, pk):
#     try:
#         task = Task.objects.get(pk=pk)
#     except Task.DoesNotExist:
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)

#     elif request.method == 'PUT':
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     elif request.method == 'DELETE':
#         task.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)



from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def get_queryset(self):
        # ارجع كل المهام بدون فلترة
        return Task.objects.all()

    def perform_create(self, serializer):
        
        serializer.save()


