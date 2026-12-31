from rest_framework import serializers


class DynamicFieldsModelSerializer(serializers.ModelSerializer):
    # Takes the names of the fields to keep: ComuneSerializer(comune, fields=["id", "code"]).
    # This is a comment and not a docstring, which OpenAPI would show for every serializer.

    def __init__(self, *args, **kwargs):
        # Don't pass the 'fields' arg up to the superclass
        fields = kwargs.pop("fields", None)

        # Instantiate the superclass normally
        super().__init__(*args, **kwargs)

        if fields is not None:
            # Drop any fields that are not specified in the `fields` argument.
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)
