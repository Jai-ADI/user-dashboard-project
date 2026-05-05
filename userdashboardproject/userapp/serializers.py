from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username',read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'address',
            'phone_number',
            'city',
            'profile_image'
        ]
        

        extra_kwargs = {
            'phone_number': {'required': False, 'allow_blank': True},
        }

    def validate_phone_number(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Only digits allowed")

        if len(value) != 10:
            raise serializers.ValidationError("Phone number must be 10 digits")

        return value

    
    def validate_city(self,value):
        if len(value) > 255:
            raise serializers.ValidationError({"city name too long "})
            
        return value

    def validate_address(self,value):
        if not value.strip():
            raise serializers.ValidationError("Address cannot be empty")

        if len(value) < 5:
            raise serializers.ValidationError("Address too short")

        if len(value) > 255:
            raise serializers.ValidationError("Address too long")

        return value
        

    def validate_email(self,value):
        if not value.endswith("@gmail.com"):
            raise serializers.ValidationError("only Gmail allowed")

        return value









class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password']
        extra_kwargs = {
            'password' : {'write_only': True}
        }

    def create(self, validated_data):
        
        user = User.objects.create_user(**validated_data)
        return user
    

class LoginSerialzer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self,data):
        user = authenticate(
            username = data['username'],
            password = data['password']
        )

        if not user:
            raise serializers.ValidationError("Invalid credentials")

        data['user'] = user
        return data