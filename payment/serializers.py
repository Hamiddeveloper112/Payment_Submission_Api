from rest_framework import serializers
from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment
        fields = '__all__'

    def validate_card_no(self, value):
        if len(value) != 16:
            raise serializers.ValidationError("Card number must be 16 digits")
        return value

    def validate_cvv(self, value):
        if len(value) != 3:
            raise serializers.ValidationError("CVV must be 3 digits")
        return value