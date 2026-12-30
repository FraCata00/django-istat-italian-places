from django.db import models


class Regione(models.Model):
    data = models.JSONField(default=dict)

    code = models.CharField(
        verbose_name="Codice Regione",
        max_length=50,
        help_text="Codice Regione",
        unique=True,
    )
    denomination = models.CharField(
        verbose_name="Denominazione Regione",
        max_length=255,
        help_text="Denominazione Regione",
    )
    geographic_partition = models.CharField(
        verbose_name="Ripartizione geografica",
        max_length=255,
        help_text="Ripartizione geografica",
    )

    class Meta:
        verbose_name = "Regione"
        verbose_name_plural = "Regioni"
        ordering = ["denomination"]

    def __str__(self):
        return f"Regione: {self.denomination}"


class Provincia(models.Model):
    data = models.JSONField(default=dict)

    region = models.ForeignKey(
        Regione,
        verbose_name="Regione",
        on_delete=models.CASCADE,
        related_name="provinces",
    )
    code = models.CharField(
        verbose_name="Codice Provincia (Storico)",
        max_length=50,
        help_text="Codice Provincia (Storico)",
        unique=True,
    )
    denomination = models.CharField(
        verbose_name="Denominazione Provincia",
        max_length=255,
        help_text="Denominazione Provincia",
    )
    geographic_partition = models.CharField(
        verbose_name="Ripartizione geografica",
        max_length=255,
        help_text="Ripartizione geografica",
    )
    auto_code = models.CharField(
        verbose_name="Sigla automobilistica",
        max_length=2,
        help_text="Sigla automobilistica",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Provincia"
        verbose_name_plural = "Province"
        ordering = ["denomination"]

    def __str__(self):
        return f"Provincia: {self.denomination}"


class Comune(models.Model):
    data = models.JSONField(default=dict)

    province = models.ForeignKey(
        Provincia,
        verbose_name="Provincia",
        on_delete=models.CASCADE,
        related_name="cities",
    )
    code = models.CharField(
        verbose_name="Codice Comune formato alfanumerico",
        max_length=50,
        help_text="Codice Comune formato alfanumerico",
        unique=True,
    )
    progressive = models.IntegerField(
        verbose_name="Progressivo del Comune",
        help_text="Progressivo del Comune",
    )
    denomination = models.CharField(
        verbose_name="Denominazione Comune",
        max_length=255,
        help_text="Denominazione Comune",
    )
    geographic_partition = models.CharField(
        verbose_name="Ripartizione geografica",
        max_length=255,
        help_text="Ripartizione geografica",
        null=True,
    )

    class Meta:
        verbose_name = "Comune"
        verbose_name_plural = "Comuni"
        ordering = ["denomination"]

    def __str__(self):
        return f"Comune: {self.denomination}"
