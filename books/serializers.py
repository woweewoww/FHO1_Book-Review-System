from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
    
    def validate_rating(self, value):
        if value < 0 or value > 5:
            raise serializers.ValidationError("Rating must be between 0.0 and 5.0")
        return value
    
    def validate_title(self, value):
        if len(value.strip()) < 1:
            raise serializers.ValidationError("Title cannot be empty")
        return value

    def validate(self, data):
        if data.get('rating', 0) > 4.5:
            data['is_featured'] = True
        return data