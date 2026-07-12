from rest_framework import serializers
from . models import Dress_tbl

class DressForm(serializers.ModelSerializer):
    class Meta:
        model = Dress_tbl
        fields = '__all__'