from django.contrib.gis.serializers.geojson import Serializer
from rest_framework import serializers

from .models import *

class SuvSerializer(serializers.Serializer):
    class Meta:
        model = Suv
        fields = "__all__"

        def validate_litr(self, value):
            if value > 19:
                raise serializers.ValidationError(
                    "Bunday katta litrlarda suv sotilmaydi"
                )
            return value

class MijozSerializer(serializers.Serializer):
    class Meta:
        model = Mijoz
        fields = "__all__"


class AdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Admin
        fields = [
            'id',
            'username',
            'password',
            'email',
            'first_name',
            'last_name',
            'yosh',
            'ish_vaqti',
        ]

        def validate_yosh(self, value):
            if value < 19:
                raise serializers.ValidationError(
                    "Yoshingiz mos kelmaydi!"
                )
            return value

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()
        return instance

class HaydovchiSerializer(serializers.Serializer):
    class Meta:
        model = Haydovchi
        fields = "__all__"

class BuyurtmaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buyurtma
        fields = [
            'id',
            'suv',
            'mijoz',
            'admin',
            'haydovchi',
            'sana',
            'miqdor',
            'umumiy_narx',
        ]
        read_only_fields = ['umumiy_narx', 'sana']

        def validate(self, data):
            mijoz = data.get('mijoz')

            if mijoz.qarz > 500000:
                raise serializers.ValidationError(
                    "Qarzingiz juda ko‘p, buyurtma qilolmaysiz!"
                )

            return data