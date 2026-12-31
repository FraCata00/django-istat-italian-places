from rest_framework import serializers

from comuni_italiani.models import Comune, Provincia, Regione
from comuni_italiani.utils.dynamic_field_serializers import DynamicFieldsModelSerializer

# Each shape of the JSON has its own class: OpenAPI generators name the types after them.


class RegioneSummarySerializer(DynamicFieldsModelSerializer):
    class Meta:
        model = Regione
        fields = ["id", "code", "denomination", "geographic_partition"]


class ProvinciaSummarySerializer(DynamicFieldsModelSerializer):
    class Meta:
        model = Provincia
        fields = ["id", "code", "denomination", "geographic_partition", "auto_code"]


class ComuneSummarySerializer(DynamicFieldsModelSerializer):
    class Meta:
        model = Comune
        fields = ["id", "code", "progressive", "denomination", "geographic_partition"]


class RegioneSerializer(DynamicFieldsModelSerializer):
    provinces = ProvinciaSummarySerializer(many=True, read_only=True)
    provinces_count = serializers.IntegerField(source="provinces.count", read_only=True)

    class Meta:
        model = Regione
        fields = ["id", "code", "denomination", "geographic_partition", "provinces", "provinces_count"]


class ProvinciaSerializer(DynamicFieldsModelSerializer):
    region = RegioneSummarySerializer(read_only=True)

    class Meta:
        model = Provincia
        fields = ["id", "region", "code", "denomination", "geographic_partition", "auto_code"]


class ComuneSerializer(DynamicFieldsModelSerializer):
    province = ProvinciaSummarySerializer(read_only=True)

    class Meta:
        model = Comune
        fields = ["id", "province", "code", "progressive", "denomination", "geographic_partition"]


class ProvinciaRetrieveSerializer(DynamicFieldsModelSerializer):
    region = RegioneSummarySerializer(read_only=True)
    cities = ComuneSummarySerializer(many=True, read_only=True)

    class Meta:
        model = Provincia
        fields = ["id", "region", "code", "denomination", "geographic_partition", "auto_code", "cities"]
