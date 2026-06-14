from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType
from .models import (
    Pilot, CabinAttendant, VehicleType, Language,
    DishRecipe, PilotSeniorityLevel, AttendantType, FlightLog
)

# ==================== SUPPORTING SERIALIZERS ====================

class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ['id', 'code', 'name']

class VehicleTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehicleType
        fields = [
            'id', 'code', 'name', 'total_seats', 'business_seats', 
            'economy_seats', 'min_pilots', 'max_pilots', 
            'min_cabin_crew', 'max_cabin_crew', 'standard_menu'
        ]

class VehicleTypeMinimalSerializer(serializers.ModelSerializer):
    """Smaller version - just basic info"""
    class Meta:
        model = VehicleType
        fields = ['id', 'code', 'name']

# ==================== PILOT SERIALIZERS ====================

class PilotListSerializer(serializers.ModelSerializer):
    """For showing list of pilots"""
    full_name = serializers.ReadOnlyField()
    is_active = serializers.SerializerMethodField()
    days_until_expiry = serializers.SerializerMethodField()

    vehicle_types = serializers.SlugRelatedField(
        source='vehicle_type',
        read_only=True,
        slug_field='name'
    )

    known_languages = serializers.StringRelatedField(many=True)

    def get_is_active(self, obj):
        return obj.is_active

    def get_days_until_expiry(self, obj):
        from django.utils import timezone
        today = timezone.now().date()
        dates = [d for d in [obj.medical_expiry, obj.type_rating_expiry] if d is not None]
        if not dates:
            return None
        return (min(dates) - today).days

    class Meta:
        model = Pilot
        fields = [
            'pilot_id', 'full_name', 'age', 'gender', 'nationality',
            'seniority_level', 'vehicle_types', 'allowed_range',
            'known_languages', 'is_active',
            'medical_expiry', 'type_rating_expiry', 'days_until_expiry'
        ]

class PilotDetailSerializer(serializers.ModelSerializer):
    """For showing ONE pilot with all details"""
    full_name = serializers.ReadOnlyField()
    is_active = serializers.SerializerMethodField()
    days_until_expiry = serializers.SerializerMethodField()
    vehicle_type = VehicleTypeSerializer(read_only=True)
    known_languages = LanguageSerializer(many=True, read_only=True)

    def get_is_active(self, obj):
        return obj.is_active

    def get_days_until_expiry(self, obj):
        from django.utils import timezone
        today = timezone.now().date()
        dates = [d for d in [obj.medical_expiry, obj.type_rating_expiry] if d is not None]
        if not dates:
            return None
        return (min(dates) - today).days

    class Meta:
        model = Pilot
        fields = [
            'pilot_id', 'first_name', 'last_name', 'full_name',
            'age', 'gender', 'nationality', 'seniority_level',
            'vehicle_type', 'allowed_range', 'known_languages',
            'is_active', 'license_number',
            'medical_expiry', 'type_rating_expiry', 'days_until_expiry',
            'created_at', 'updated_at'
        ]

class PilotCreateUpdateSerializer(serializers.ModelSerializer):
    """For creating or updating a pilot"""
    known_languages = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Language.objects.all()
    )

    class Meta:
        model = Pilot
        fields = [
            'first_name', 'last_name', 'age', 'gender', 'nationality',
            'seniority_level', 'vehicle_type', 'allowed_range',
            'known_languages', 'license_number',
            'medical_expiry', 'type_rating_expiry'
        ]

# ==================== CABIN CREW SERIALIZERS ====================

class DishRecipeSerializer(serializers.ModelSerializer):
    chef_name = serializers.CharField(source='chef.full_name', read_only=True)
    
    class Meta:
        model = DishRecipe
        fields = [
            'id', 'name', 'description', 'cuisine_type',
            'preparation_time', 'chef', 'chef_name', 'is_active'
        ]

class CabinAttendantListSerializer(serializers.ModelSerializer):
    """For showing list of cabin attendants"""
    full_name = serializers.ReadOnlyField()
    is_active = serializers.SerializerMethodField()
    days_until_expiry = serializers.SerializerMethodField()

    vehicle_types = serializers.SlugRelatedField(
        source='allowed_vehicle_types',
        many=True,
        read_only=True,
        slug_field='name'
    )

    known_languages = serializers.StringRelatedField(many=True)

    known_recipes = serializers.SlugRelatedField(
        source='recipes',
        many=True,
        read_only=True,
        slug_field='name'
    )

    def get_is_active(self, obj):
        return obj.is_active

    def get_days_until_expiry(self, obj):
        from django.utils import timezone
        today = timezone.now().date()
        dates = [d for d in [obj.cabin_crew_license_expiry, obj.safety_training_expiry] if d is not None]
        if not dates:
            return None
        return (min(dates) - today).days

    class Meta:
        model = CabinAttendant
        fields = [
            'attendant_id', 'full_name', 'age', 'gender', 'nationality',
            'attendant_type', 'vehicle_types', 'known_languages',
            'known_recipes', 'is_active',
            'cabin_crew_license_expiry', 'safety_training_expiry', 'days_until_expiry'
        ]

class CabinAttendantDetailSerializer(serializers.ModelSerializer):
    """For showing ONE cabin attendant with all details"""
    full_name = serializers.ReadOnlyField()
    is_active = serializers.SerializerMethodField()
    days_until_expiry = serializers.SerializerMethodField()
    allowed_vehicle_types = VehicleTypeSerializer(many=True, read_only=True)
    known_languages = LanguageSerializer(many=True, read_only=True)
    recipes = DishRecipeSerializer(many=True, read_only=True)

    def get_is_active(self, obj):
        return obj.is_active

    def get_days_until_expiry(self, obj):
        from django.utils import timezone
        today = timezone.now().date()
        dates = [d for d in [obj.cabin_crew_license_expiry, obj.safety_training_expiry] if d is not None]
        if not dates:
            return None
        return (min(dates) - today).days

    class Meta:
        model = CabinAttendant
        fields = [
            'attendant_id', 'first_name', 'last_name', 'full_name',
            'age', 'gender', 'nationality', 'attendant_type',
            'allowed_vehicle_types', 'known_languages', 'is_active',
            'employee_number', 'recipes',
            'cabin_crew_license_expiry', 'safety_training_expiry', 'days_until_expiry',
            'created_at', 'updated_at'
        ]

class CabinAttendantCreateUpdateSerializer(serializers.ModelSerializer):
    """For creating or updating a cabin attendant"""
    known_languages = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Language.objects.all()
    )
    allowed_vehicle_types = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=VehicleType.objects.all()
    )

    class Meta:
        model = CabinAttendant
        fields = [
            'first_name', 'last_name', 'age', 'gender', 'nationality',
            'attendant_type', 'allowed_vehicle_types', 'known_languages',
            'employee_number', 'cabin_crew_license_expiry', 'safety_training_expiry'
        ]

# ==================== RECIPE SERIALIZERS ====================

class DishRecipeCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DishRecipe
        fields = [
            'name', 'description', 'cuisine_type',
            'preparation_time', 'chef', 'is_active'
        ]
    
    def validate_chef(self, value):
        if value.attendant_type != AttendantType.CHEF:
            raise serializers.ValidationError(
                "Recipes can only be assigned to attendants with CHEF type"
            )
        return value


# ==================== FLIGHT LOG SERIALIZERS ====================

class FlightLogSerializer(serializers.ModelSerializer):
    """Read serializer — returns full log data including crew_type resolved from content_type."""
    crew_type = serializers.SerializerMethodField()

    def get_crew_type(self, obj):
        model_name = obj.content_type.model  # 'pilot' or 'cabinattendant'
        return 'PILOT' if model_name == 'pilot' else 'CABIN'

    class Meta:
        model = FlightLog
        fields = [
            'id', 'object_id', 'crew_type',
            'flight_date', 'duration_hours', 'flight_number', 'created_at',
        ]


class FlightLogCreateSerializer(serializers.Serializer):
    """Write serializer — accepts crew_id + crew_type to resolve GenericFK."""
    crew_id = serializers.IntegerField()
    crew_type = serializers.ChoiceField(choices=['PILOT', 'CABIN'])
    flight_date = serializers.DateTimeField()
    duration_hours = serializers.DecimalField(max_digits=4, decimal_places=2)
    flight_number = serializers.CharField(max_length=20)

    def validate(self, data):
        crew_type = data['crew_type']
        crew_id = data['crew_id']
        if crew_type == 'PILOT':
            model_class = Pilot
            id_field = 'pilot_id'
        else:
            model_class = CabinAttendant
            id_field = 'attendant_id'

        if not model_class.objects.filter(**{id_field: crew_id}).exists():
            raise serializers.ValidationError(
                f"{crew_type} with id={crew_id} not found."
            )
        data['_model_class'] = model_class
        data['_id_field'] = id_field
        return data

    def create(self, validated_data):
        model_class = validated_data.pop('_model_class')
        id_field = validated_data.pop('_id_field')
        crew_id = validated_data.pop('crew_id')
        validated_data.pop('crew_type')

        crew_instance = model_class.objects.get(**{id_field: crew_id})
        ct = ContentType.objects.get_for_model(model_class)

        return FlightLog.objects.create(
            content_type=ct,
            object_id=crew_instance.pk,
            **validated_data,
        )
