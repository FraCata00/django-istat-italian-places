from django.db.models.functions import Length
from rest_framework.viewsets import ReadOnlyModelViewSet

from comuni_italiani.filters import ComuneFilters, ProvinciaFilters, RegioneFilters
from comuni_italiani.models import Comune, Provincia, Regione
from comuni_italiani.serializers import (
    ComuneSerializer,
    ProvinciaRetrieveSerializer,
    ProvinciaSerializer,
    RegioneSerializer,
)


class LengthOfDenominationROMV(ReadOnlyModelViewSet):
    """
    Orders by name or, during a search, puts the shortest names first.
    The primary key comes last: comuni can have the same name, and pagination
    needs an order that never changes.
    """

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.query_params.get("search"):
            return queryset.order_by(Length("denomination"), "denomination", "pk")
        return queryset.order_by("denomination", "pk")


class RegioniAPIView(LengthOfDenominationROMV):
    serializer_class = RegioneSerializer
    queryset = Regione.objects.prefetch_related("provinces").all()
    search_fields = ["denomination"]
    filterset_class = RegioneFilters


class ProvinciaAPIView(LengthOfDenominationROMV):
    queryset = Provincia.objects.select_related("region").all()
    search_fields = ["denomination"]
    filterset_class = ProvinciaFilters

    def get_queryset(self):
        queryset = super().get_queryset()
        # only the detail serializer lists the cities
        if self.action == "retrieve":
            return queryset.prefetch_related("cities")
        return queryset

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProvinciaRetrieveSerializer
        return ProvinciaSerializer


class ComuneAPIView(LengthOfDenominationROMV):
    serializer_class = ComuneSerializer
    queryset = Comune.objects.select_related("province").all()
    search_fields = ["denomination"]
    filterset_class = ComuneFilters
