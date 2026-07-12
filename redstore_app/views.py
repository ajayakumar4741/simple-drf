from django.shortcuts import render
from rest_framework.response import Response
from . models import Dress_tbl
from . serializers import DressForm
from rest_framework.decorators import api_view
# Create your views here.

@api_view(['GET'])
def dress_view(request):
    obj = Dress_tbl.objects.all()
    form = DressForm(obj,many=True)
    return Response(form.data)

@api_view(['GET'])
def one_dress_view(request,pk):
    obj = Dress_tbl.objects.get(id=pk)
    form = DressForm(obj,many=False)
    return Response(form.data)

@api_view(['POST'])
def post_dress(request):
    form = DressForm(data=request.data)
    if form.is_valid():
        form.save()
    return Response(form.data)

@api_view(['PUT'])
def update_dress(request,pk):
    obj = Dress_tbl.objects.get(id=pk)
    form = DressForm(instance=obj,data=request.data)
    if form.is_valid():
        form.save()
    return Response(form.data)

@api_view(['PATCH'])
def update_one(request,pk):
    obj = Dress_tbl.objects.get(id=pk)
    one = {"dress_name":request.data.get('dress_name')}
    form = DressForm(instance=obj,data=one,partial=True)
    if form.is_valid():
        form.save()
    return Response(form.data)

@api_view(['DELETE'])
def Delete(request,pk):
    obj = Dress_tbl.objects.get(id=pk)
    obj.delete()
    return Response('Item Deleted Successfull')
    