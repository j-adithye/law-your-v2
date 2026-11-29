from rest_framework import serializers
from .models import Section


class SectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Section
        fields = ['number','title','body','illustrations','explanations','exceptions']
        
        
class SearchQuerySerializer(serializers.Serializer):
    q = serializers.CharField(min_length=3, max_length=500)
    limit = serializers.IntegerField(default=5, min_value=1, max_value=10)


class AskRequestSerializer(serializers.Serializer):
    question = serializers.CharField(
        min_length=3,
        max_length=500,
        error_messages={
            "required": "Please send a question.",
            "blank": "Question can't be empty.",
            "min_length": "Question is too short.",
            "max_length": "Question is too long (max 500 characters).",
        },
    )


class AskResponseSerializer(serializers.Serializer):
    answer = serializers.CharField()
    citations = serializers.ListField(child=serializers.IntegerField())
    found = serializers.BooleanField()
    disclaimer = 'iam an ai assistant and can make mistakes this is not legal advice'