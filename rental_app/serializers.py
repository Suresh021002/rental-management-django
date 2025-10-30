from rest_framework import serializers
from .models import Rule, Fees, Unit

class RuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rule
        fields = '__all__'

class FeesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fees
        fields = '__all__'

class UnitSerializer(serializers.ModelSerializer):
    rule = RuleSerializer(read_only=True)
    rule_id = serializers.PrimaryKeyRelatedField(queryset=Rule.objects.all(), source='rule', write_only=True)
    fees = FeesSerializer()

    class Meta:
        model = Unit
        fields = ['id','name','current_rent','proposed_rent','current_mtm','proposed_mtm','rule','rule_id','fees']

    def create(self, validated_data):
        fees_data = validated_data.pop('fees')
        fees = Fees.objects.create(**fees_data)
        return Unit.objects.create(fees=fees, **validated_data)

    def update(self, instance, validated_data):
        fees_data = validated_data.pop('fees', None)
        if fees_data:
            for k,v in fees_data.items():
                setattr(instance.fees, k, v)
            instance.fees.save()
        for k,v in validated_data.items():
            setattr(instance, k, v)
        instance.save()
        return instance
