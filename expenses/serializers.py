from rest_framework import serializers
from .models import Expense, Category
class ExpenseSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(write_only=True)
    category = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Expense
        fields = ["amount", "date", "category", "category_name", "id", "created_at", "updated_at", "description"]
        read_only_fields = ["created_at", "updated_at"]

    def validate_category_name(self, value):
        cleaned_name = value.strip().lower()

        if cleaned_name: return cleaned_name
        else: raise serializers.ValidationError("Category cannot be blank.")

    def create(self, validated_data):
        category_name = validated_data.pop("category_name")
        user = self.context["request"].user

        category, _ = Category.objects.get_or_create(user=user, name=category_name)
        expense = Expense.objects.create(category=category, **validated_data)
        return expense
    
    def update(self, instance, validated_data):
        category = validated_data.pop("category_name", None)
        if category:
            user = self.context["request"].user
            category, _ = Category.objects.get_or_create(user=user, name=category)
            instance.category = category
        return super().update(instance, validated_data)

        


